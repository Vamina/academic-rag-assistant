import json
import shutil
from pathlib import Path

import torch

from docling.datamodel.accelerator_options import AcceleratorDevice, AcceleratorOptions
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling_core.types.doc import PictureItem, TableItem


PDF_DIR = Path("data_step00")
MARKDOWN_DIR = Path("data_step01")
IMAGE_RESOLUTION_SCALE = 2.0


def choose_scope(paths, label):
    print(f"Found {len(paths)} {label}.")
    print(f"First {label[:-1]}: {paths[0]}")
    choice = input("Process [1] first document or [a] all documents? ").strip().lower()

    if choice in {"a", "all", "tous", "tout"}:
        return paths

    return paths[:1]


def build_converter():
    pipeline_options = PdfPipelineOptions()
    pipeline_options.images_scale = IMAGE_RESOLUTION_SCALE
    pipeline_options.generate_picture_images = True
    pipeline_options.accelerator_options = AcceleratorOptions(
        num_threads=8,
        device=AcceleratorDevice.AUTO,
    )

    return DocumentConverter(
        format_options={
            InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options),
        }
    )


def print_acceleration_status():
    print(f"Torch version: {torch.__version__}")
    print("Docling accelerator requested: AUTO")

    if torch.cuda.is_available():
        print(f"Running with GPU available: {torch.cuda.get_device_name(0)}")
        print(f"Torch CUDA version: {torch.version.cuda}")
    else:
        print("Running on CPU: CUDA is not available to Torch in this environment.")


def get_page_no(element):
    provenance = getattr(element, "prov", None) or []
    if not provenance:
        return None

    return provenance[0].page_no


def write_docling_markdown(document, output_path, images_dir):
    images_dir.mkdir(parents=True, exist_ok=True)
    manifest = {}
    lines = []
    current_page = None
    image_index_by_page = {}

    for element, _level in document.iterate_items():
        page_no = get_page_no(element)
        if page_no is not None and page_no != current_page:
            current_page = page_no
            lines.append(f"\n<!-- page: {page_no} -->\n")

        if isinstance(element, PictureItem):
            image = element.get_image(document)
            if image is None or page_no is None:
                continue

            image_index_by_page[page_no] = image_index_by_page.get(page_no, 0) + 1
            image_name = f"page_{page_no:03d}_image_{image_index_by_page[page_no]:03d}.png"
            image_path = images_dir / image_name
            image.save(image_path, "PNG")
            image_ref = f"images/{image_name}"
            manifest[image_ref] = {"page": page_no, "type": "picture"}
            lines.append(f"![Image page {page_no}]({image_ref})")
            continue

        if isinstance(element, TableItem):
            table_markdown = element.export_to_markdown(doc=document).strip()
            if table_markdown:
                lines.append(table_markdown)

            image = element.get_image(document)
            if image is not None and page_no is not None:
                image_index_by_page[page_no] = image_index_by_page.get(page_no, 0) + 1
                image_name = f"page_{page_no:03d}_image_{image_index_by_page[page_no]:03d}.png"
                image_path = images_dir / image_name
                image.save(image_path, "PNG")
                image_ref = f"images/{image_name}"
                manifest[image_ref] = {"page": page_no, "type": "table"}
                lines.append(f"![Table page {page_no}]({image_ref})")
            continue

        text = (getattr(element, "text", "") or "").strip()
        if not text:
            continue

        if type(element).__name__ == "SectionHeaderItem":
            lines.append(f"## {text}")
        else:
            lines.append(text)

    output_path.write_text("\n\n".join(lines).strip() + "\n", encoding="utf-8")
    manifest_path = output_path.parent / "images_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    return len(manifest), manifest_path


def main():
    pdf_paths = sorted(PDF_DIR.glob("*.pdf"))
    if not pdf_paths:
        raise FileNotFoundError(f"No PDF files found in {PDF_DIR.resolve()}")

    pdf_paths = choose_scope(pdf_paths, "PDF files")
    if MARKDOWN_DIR.exists():
        shutil.rmtree(MARKDOWN_DIR)
    MARKDOWN_DIR.mkdir(parents=True, exist_ok=True)
    print_acceleration_status()
    converter = build_converter()

    for pdf_path in pdf_paths:
        document_dir = MARKDOWN_DIR / pdf_path.stem
        images_dir = document_dir / "images"
        output_path = document_dir / f"{pdf_path.stem}.md"
        document_dir.mkdir(parents=True, exist_ok=True)
        print(f"Converting {pdf_path} -> {output_path}")

        result = converter.convert(str(pdf_path))
        image_count, manifest_path = write_docling_markdown(
            result.document,
            output_path,
            images_dir,
        )
        markdown = output_path.read_text(encoding="utf-8")
        output_path.write_text(f"<!-- source_pdf: {pdf_path.as_posix()} -->\n\n{markdown}", encoding="utf-8")
        print(f"Saved {image_count} image assets to {images_dir}")
        print(f"Wrote image manifest to {manifest_path}")

    print(f"Converted {len(pdf_paths)} PDF files to {MARKDOWN_DIR.resolve()}")


if __name__ == "__main__":
    main()
