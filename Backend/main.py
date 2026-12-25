# ============================================================
# HYBRID QUANTUM MEDICINAL PLANT AI
# BACKEND - FASTAPI
# ============================================================

import os
import base64
import urllib.request
from io import BytesIO
from html import escape

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

from PIL import Image

from fastapi import (
    FastAPI,
    File,
    UploadFile,
    Form
)

from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

from torchvision import transforms

from pytorch_grad_cam import GradCAM
from pytorch_grad_cam.utils.model_targets import ClassifierOutputTarget
from pytorch_grad_cam.utils.image import show_cam_on_image

# ============================================================
# REPORTLAB
# ============================================================

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle
)
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image as PDFImage,
    Table,
    TableStyle
)

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# ============================================================
# PROJECT IMPORTS
# ============================================================

from Backend.model import HybridQuantumEfficientNet
from Backend.plant_info import get_plant_info


# ============================================================
# SETTINGS
# ============================================================

NUM_CLASSES = 40
N_QUBITS = 8

DEVICE = torch.device("cpu")

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "hybrid_quantum_efficientnetb3_final.pth"
)


# ============================================================
# PLANT CLASS NAMES
# ============================================================

CLASS_NAMES = [
    "Aloevera",
    "Amla",
    "Amruta_Balli",
    "Arali",
    "Ashoka",
    "Ashwagandha",
    "Avacado",
    "Bamboo",
    "Basale",
    "Betel",
    "Betel_Nut",
    "Brahmi",
    "Castor",
    "Curry_Leaf",
    "Doddapatre",
    "Ekka",
    "Ganike",
    "Gauva",
    "Geranium",
    "Henna",
    "Hibiscus",
    "Honge",
    "Insulin",
    "Jasmine",
    "Lemon",
    "Lemon_grass",
    "Mango",
    "Mint",
    "Nagadali",
    "Neem",
    "Nithyapushpa",
    "Nooni",
    "Pappaya",
    "Pepper",
    "Pomegranate",
    "Raktachandini",
    "Rose",
    "Sapota",
    "Tulasi",
    "Wood_sorel"
]


# ============================================================
# IMAGE TRANSFORMATION
# ============================================================

transform = transforms.Compose([
    transforms.Resize((300, 300)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[
            0.485,
            0.456,
            0.406
        ],
        std=[
            0.229,
            0.224,
            0.225
        ]
    )
])


# ============================================================
# FASTAPI APP
# ============================================================

app = FastAPI(
    title="Hybrid Quantum Medicinal Plant Classifier",
    description=(
        "Medicinal plant classification using "
        "EfficientNet-B3 and Quantum AI."
    ),
    version="4.0.0"
)


# ============================================================
# CORS
# ============================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# ============================================================
# UNICODE PDF FONTS
# ============================================================

FONT_DIR = os.path.join(
    BASE_DIR,
    "fonts"
)

os.makedirs(
    FONT_DIR,
    exist_ok=True
)


# ------------------------------------------------------------
# Noto Sans Telugu
# ------------------------------------------------------------

TELUGU_FONT_PATH = os.path.join(
    FONT_DIR,
    "NotoSansTelugu-Regular.ttf"
)

TELUGU_FONT_URL = (
    "https://github.com/notofonts/telugu/"
    "raw/main/fonts/ttf/NotoSansTelugu/"
    "NotoSansTelugu-Regular.ttf"
)


# ------------------------------------------------------------
# Noto Sans Devanagari
# ------------------------------------------------------------

HINDI_FONT_PATH = os.path.join(
    FONT_DIR,
    "NotoSansDevanagari-Regular.ttf"
)

HINDI_FONT_URL = (
    "https://github.com/notofonts/devanagari/"
    "raw/main/fonts/ttf/NotoSansDevanagari/"
    "NotoSansDevanagari-Regular.ttf"
)


# ------------------------------------------------------------
# English fallback
# ------------------------------------------------------------

ENGLISH_FONT_PATH = r"C:\Windows\Fonts\arial.ttf"


def download_font_if_missing(
    font_path,
    font_url
):
    """
    Download Unicode font only when it does not exist.
    """

    if os.path.exists(font_path):
        return True

    try:
        print(
            "Downloading PDF Unicode font:"
        )

        print(
            os.path.basename(font_path)
        )

        urllib.request.urlretrieve(
            font_url,
            font_path
        )

        print(
            "Font downloaded successfully."
        )

        return True

    except Exception as error:

        print(
            "Font download failed:",
            error
        )

        return False


# ============================================================
# REGISTER PDF FONTS
# ============================================================

PDF_FONT_EN = "Helvetica"
PDF_FONT_TE = "Helvetica"
PDF_FONT_HI = "Helvetica"


# English
if os.path.exists(
    ENGLISH_FONT_PATH
):

    try:

        pdfmetrics.registerFont(
            TTFont(
                "ArialUnicodeSafe",
                ENGLISH_FONT_PATH
            )
        )

        PDF_FONT_EN = "ArialUnicodeSafe"

        print(
            "English PDF font loaded."
        )

    except Exception as error:

        print(
            "English font error:",
            error
        )


# Telugu
if download_font_if_missing(
    TELUGU_FONT_PATH,
    TELUGU_FONT_URL
):

    try:

        pdfmetrics.registerFont(
            TTFont(
                "NotoTelugu",
                TELUGU_FONT_PATH
            )
        )

        PDF_FONT_TE = "NotoTelugu"

        print(
            "Telugu PDF font loaded."
        )

    except Exception as error:

        print(
            "Telugu font registration error:",
            error
        )


# Hindi
if download_font_if_missing(
    HINDI_FONT_PATH,
    HINDI_FONT_URL
):

    try:

        pdfmetrics.registerFont(
            TTFont(
                "NotoDevanagari",
                HINDI_FONT_PATH
            )
        )

        PDF_FONT_HI = "NotoDevanagari"

        print(
            "Hindi PDF font loaded."
        )

    except Exception as error:

        print(
            "Hindi font registration error:",
            error
        )


print(
    "PDF Fonts:"
)

print(
    "English:",
    PDF_FONT_EN
)

print(
    "Telugu:",
    PDF_FONT_TE
)

print(
    "Hindi:",
    PDF_FONT_HI
)


# ============================================================
# FONT DETECTION
# ============================================================

def contains_telugu(text):

    if not text:
        return False

    for char in str(text):

        code = ord(char)

        if (
            0x0C00
            <= code
            <= 0x0C7F
        ):
            return True

    return False


def contains_hindi(text):

    if not text:
        return False

    for char in str(text):

        code = ord(char)

        if (
            0x0900
            <= code
            <= 0x097F
        ):
            return True

    return False


def get_pdf_font(text):

    text = str(
        text
        if text is not None
        else ""
    )

    if contains_telugu(text):
        return PDF_FONT_TE

    if contains_hindi(text):
        return PDF_FONT_HI

    return PDF_FONT_EN


# ============================================================
# MODEL LOAD
# ============================================================

print("=" * 60)

print(
    "Loading Hybrid Quantum Medicinal Plant Model"
)

print("=" * 60)


if not os.path.exists(
    MODEL_PATH
):

    raise FileNotFoundError(
        "Model file not found:\n"
        + MODEL_PATH
    )


model = HybridQuantumEfficientNet(
    num_classes=NUM_CLASSES,
    n_qubits=N_QUBITS
)


state_dict = torch.load(
    MODEL_PATH,
    map_location=DEVICE
)


model.load_state_dict(
    state_dict,
    strict=True
)


model.to(
    DEVICE
)

model.eval()


print(
    "Model loaded successfully."
)

print(
    "Device:",
    DEVICE
)

print(
    "Classes:",
    NUM_CLASSES
)


# ============================================================
# FIND LAST CONVOLUTION LAYER
# ============================================================

def find_last_conv_layer(
    network: nn.Module
):

    conv_layers = []

    for name, layer in network.named_modules():

        if isinstance(
            layer,
            nn.Conv2d
        ):

            conv_layers.append(
                (
                    name,
                    layer
                )
            )

    if not conv_layers:

        raise RuntimeError(
            "No Conv2d layer found."
        )

    layer_name, target_layer = (
        conv_layers[-1]
    )

    print(
        "Grad-CAM target layer:",
        layer_name
    )

    return target_layer


GRADCAM_TARGET_LAYER = (
    find_last_conv_layer(model)
)


# ============================================================
# GREEN PIXEL CHECK
# ============================================================

def get_green_ratio(
    image: Image.Image
) -> float:

    hsv = np.array(
        image.convert("HSV")
    )

    h = (
        hsv[:, :, 0]
        .astype(np.float32)
        * (180.0 / 255.0)
    )

    s = hsv[:, :, 1]

    v = hsv[:, :, 2]

    green_mask = (
        (h >= 25)
        &
        (h <= 95)
        &
        (s >= 40)
        &
        (v >= 40)
    )

    return float(
        np.mean(green_mask)
    )


def is_valid_plant_image(
    image: Image.Image
) -> bool:

    green_ratio = (
        get_green_ratio(image)
    )

    return (
        green_ratio >= 0.06
    )


# ============================================================
# GRAD-CAM
# ============================================================

def generate_gradcam(
    image_tensor,
    original_image,
    target_class_index
):

    model.eval()

    model.zero_grad(
        set_to_none=True
    )

    targets = [
        ClassifierOutputTarget(
            target_class_index
        )
    ]

    with GradCAM(
        model=model,
        target_layers=[
            GRADCAM_TARGET_LAYER
        ]
    ) as cam:

        grayscale_cam = cam(
            input_tensor=image_tensor,
            targets=targets
        )[0]

    display_image = (
        original_image.resize(
            (300, 300)
        )
    )

    rgb_image = (
        np.asarray(
            display_image
        )
        .astype(np.float32)
        / 255.0
    )

    visualization = (
        show_cam_on_image(
            rgb_image,
            grayscale_cam,
            use_rgb=True
        )
    )

    heatmap_image = (
        Image.fromarray(
            visualization
        )
    )

    buffer = BytesIO()

    heatmap_image.save(
        buffer,
        format="PNG"
    )

    encoded = base64.b64encode(
        buffer.getvalue()
    ).decode("utf-8")

    return (
        "data:image/png;base64,"
        + encoded
    )


# ============================================================
# ROOT
# ============================================================

@app.get("/")
def home():

    return {

        "message":
            "Hybrid Quantum Medicinal Plant "
            "Classifier API is running",

        "status":
            "online",

        "model":
            "EfficientNet-B3 + 8-Qubit Quantum Layer",

        "gradcam":
            True,

        "classes":
            NUM_CLASSES

    }


# ============================================================
# HEALTH
# ============================================================

@app.get("/health")
def health():

    return {

        "status":
            "healthy",

        "model_loaded":
            True,

        "device":
            str(DEVICE),

        "gradcam":
            True

    }


# ============================================================
# PREDICTION API
# ============================================================

@app.post("/predict")
async def predict(
    file: UploadFile = File(...)
):

    # --------------------------------------------------------
    # FILE TYPE
    # --------------------------------------------------------

    allowed_types = [
        "image/jpeg",
        "image/jpg",
        "image/png",
        "image/webp"
    ]

    if file.content_type not in allowed_types:

        return {

            "success":
                False,

            "error":
                "Please upload JPG, JPEG, PNG "
                "or WEBP image."

        }


    # --------------------------------------------------------
    # READ IMAGE
    # --------------------------------------------------------

    try:

        image_bytes = (
            await file.read()
        )

        image = (
            Image.open(
                BytesIO(
                    image_bytes
                )
            )
            .convert("RGB")
        )

    except Exception as error:

        print(
            "Image error:",
            error
        )

        return {

            "success":
                False,

            "error":
                "Unable to read image."

        }


    # --------------------------------------------------------
    # VALIDATE PLANT IMAGE
    # --------------------------------------------------------

    if not is_valid_plant_image(
        image
    ):

        return {

            "success":
                False,

            "invalid_image":
                True,

            "error":
                "This doesn't look like "
                "a plant leaf image. "
                "Please upload a clear "
                "photo of a leaf."

        }


    # --------------------------------------------------------
    # PREPROCESS
    # --------------------------------------------------------

    image_tensor = transform(
        image
    )

    image_tensor = (
        image_tensor.unsqueeze(0)
    )

    image_tensor = (
        image_tensor.to(DEVICE)
    )


    # --------------------------------------------------------
    # MODEL PREDICTION
    # --------------------------------------------------------

    try:

        with torch.no_grad():

            outputs = model(
                image_tensor
            )

            probabilities = (
                F.softmax(
                    outputs,
                    dim=1
                )[0]
            )

            top_probabilities, top_indices = (
                torch.topk(
                    probabilities,
                    k=5
                )
            )

    except Exception as error:

        print(
            "Prediction error:",
            error
        )

        return {

            "success":
                False,

            "error":
                "Prediction failed: "
                + str(error)

        }


    # --------------------------------------------------------
    # TOP 5
    # --------------------------------------------------------

    predictions = []

    for probability, index in zip(
        top_probabilities.cpu(),
        top_indices.cpu()
    ):

        class_index = int(
            index.item()
        )

        predictions.append({

            "plant":
                CLASS_NAMES[
                    class_index
                ],

            "confidence":
                round(
                    float(
                        probability
                    ) * 100,
                    2
                )

        })


    # --------------------------------------------------------
    # BEST RESULT
    # --------------------------------------------------------

    best_prediction = (
        predictions[0]
    )

    predicted_class_index = int(
        top_indices[0].item()
    )


    # --------------------------------------------------------
    # GRAD-CAM
    # --------------------------------------------------------

    gradcam_image = None

    gradcam_available = False

    gradcam_error = None

    try:

        gradcam_image = (
            generate_gradcam(
                image_tensor,
                image,
                predicted_class_index
            )
        )

        gradcam_available = True

    except Exception as error:

        gradcam_error = str(
            error
        )

        print(
            "Grad-CAM error:",
            gradcam_error
        )


    # --------------------------------------------------------
    # MEDICINAL INFORMATION
    # --------------------------------------------------------

    medicinal_info = (
        get_plant_info(
            best_prediction[
                "plant"
            ]
        )
    )


    # --------------------------------------------------------
    # RESPONSE
    # --------------------------------------------------------

    response = {

        "success":
            True,

        "prediction": {

            "plant":
                best_prediction[
                    "plant"
                ],

            "confidence":
                best_prediction[
                    "confidence"
                ]

        },

        "top_5_predictions":
            predictions,

        "medicinal_info":
            medicinal_info,

        "gradcam_image":
            gradcam_image,

        "gradcam_available":
            gradcam_available

    }


    if gradcam_error:

        response[
            "gradcam_error"
        ] = gradcam_error


    return response


# ============================================================
# PDF HELPERS
# ============================================================

def pdf_paragraph(
    text,
    style_name,
    styles
):

    text = str(
        text
        if text is not None
        else "-"
    )

    selected_font = (
        get_pdf_font(text)
    )

    base_style = styles[
        style_name
    ]

    style = ParagraphStyle(
        name=(
            style_name
            + "_"
            + selected_font
        ),
        parent=base_style,
        fontName=selected_font
    )

    return Paragraph(
        escape(text),
        style
    )


def make_pdf_style(
    name,
    parent,
    font_name,
    **kwargs
):

    return ParagraphStyle(
        name,
        parent=parent,
        fontName=font_name,
        **kwargs
    )


# ============================================================
# PDF REPORT
# ============================================================

@app.post("/download-report")
async def download_report(

    file: UploadFile = File(...),

    plant_name: str = Form(
        "Unknown Plant"
    ),

    confidence: str = Form(
        "0"
    ),

    scientific_name: str = Form(
        "-"
    ),

    why_medicinal: str = Form(
        "-"
    ),

    parts_used: str = Form(
        "-"
    ),

    uses: str = Form(
        "-"
    ),

    precautions: str = Form(
        "-"
    ),

    gradcam_image: str = Form(
        ""
    )

):

    try:

        # ----------------------------------------------------
        # READ ORIGINAL IMAGE
        # ----------------------------------------------------

        image_bytes = (
            await file.read()
        )


        # ----------------------------------------------------
        # PDF BUFFER
        # ----------------------------------------------------

        pdf_buffer = BytesIO()


        # ----------------------------------------------------
        # DOCUMENT
        # ----------------------------------------------------

        doc = SimpleDocTemplate(

            pdf_buffer,

            pagesize=A4,

            rightMargin=40,
            leftMargin=40,
            topMargin=40,
            bottomMargin=40

        )


        # ----------------------------------------------------
        # BASE STYLES
        # ----------------------------------------------------

        styles = (
            getSampleStyleSheet()
        )


        # English styles
        title_style = make_pdf_style(

            "PDFTitle",

            styles["Title"],

            PDF_FONT_EN,

            alignment=TA_CENTER,

            fontSize=20,

            leading=24,

            spaceAfter=8

        )


        subtitle_style = make_pdf_style(

            "PDFSubtitle",

            styles["Normal"],

            PDF_FONT_EN,

            alignment=TA_CENTER,

            fontSize=10,

            leading=14,

            spaceAfter=18

        )


        heading_style = make_pdf_style(

            "PDFHeading",

            styles["Heading2"],

            PDF_FONT_EN,

            fontSize=13,

            leading=17,

            spaceBefore=12,

            spaceAfter=6

        )


        body_style = make_pdf_style(

            "PDFBody",

            styles["BodyText"],

            PDF_FONT_EN,

            fontSize=10,

            leading=14,

            spaceAfter=6

        )


        small_style = make_pdf_style(

            "PDFSmall",

            styles["BodyText"],

            PDF_FONT_EN,

            fontSize=8,

            leading=11

        )


        # ----------------------------------------------------
        # STORY
        # ----------------------------------------------------

        story = []


        # ----------------------------------------------------
        # TITLE
        # ----------------------------------------------------

        story.append(

            Paragraph(

                "Medicinal Plant AI Report",

                title_style

            )

        )


        story.append(

            Paragraph(

                "Hybrid Quantum Medicinal Plant AI",

                subtitle_style

            )

        )


        # ----------------------------------------------------
        # ORIGINAL IMAGE
        # ----------------------------------------------------

        try:

            image_stream = (
                BytesIO(
                    image_bytes
                )
            )

            plant_image = PDFImage(

                image_stream,

                width=280,

                height=210,

                kind="proportional"

            )

            story.append(
                plant_image
            )

            story.append(
                Spacer(1, 15)
            )

        except Exception as error:

            print(
                "PDF image error:",
                error
            )


        # ----------------------------------------------------
        # CONFIDENCE
        # ----------------------------------------------------

        try:

            confidence_number = float(
                confidence
            )

        except:

            confidence_number = 0


        # ----------------------------------------------------
        # RESULT TABLE
        # ----------------------------------------------------

        result_data = [

            [

                Paragraph(
                    "<b>Plant Name</b>",
                    body_style
                ),

                pdf_paragraph(
                    plant_name,
                    "BodyText",
                    {
                        "BodyText":
                            body_style
                    }
                )

            ],

            [

                Paragraph(
                    "<b>Confidence</b>",
                    body_style
                ),

                Paragraph(
                    f"{confidence_number:.2f}%",
                    body_style
                )

            ],

            [

                Paragraph(
                    "<b>Scientific Name</b>",
                    body_style
                ),

                pdf_paragraph(
                    scientific_name,
                    "BodyText",
                    {
                        "BodyText":
                            body_style
                    }
                )

            ],

            [

                Paragraph(
                    "<b>Parts Used</b>",
                    body_style
                ),

                pdf_paragraph(
                    parts_used,
                    "BodyText",
                    {
                        "BodyText":
                            body_style
                    }
                )

            ]

        ]


        result_table = Table(

            result_data,

            colWidths=[
                130,
                350
            ]

        )


        result_table.setStyle(

            TableStyle([

                (

                    "BACKGROUND",

                    (0, 0),

                    (0, -1),

                    colors.HexColor(
                        "#eaf5ed"
                    )

                ),

                (

                    "BOX",

                    (0, 0),

                    (-1, -1),

                    0.7,

                    colors.HexColor(
                        "#c8ddce"
                    )

                ),

                (

                    "INNERGRID",

                    (0, 0),

                    (-1, -1),

                    0.4,

                    colors.HexColor(
                        "#dce9df"
                    )

                ),

                (

                    "VALIGN",

                    (0, 0),

                    (-1, -1),

                    "TOP"

                ),

                (

                    "LEFTPADDING",

                    (0, 0),

                    (-1, -1),

                    8

                ),

                (

                    "RIGHTPADDING",

                    (0, 0),

                    (-1, -1),

                    8

                ),

                (

                    "TOPPADDING",

                    (0, 0),

                    (-1, -1),

                    7

                ),

                (

                    "BOTTOMPADDING",

                    (0, 0),

                    (-1, -1),

                    7

                )

            ])

        )


        story.append(
            result_table
        )


        # ----------------------------------------------------
        # WHY MEDICINAL
        # ----------------------------------------------------

        story.append(

            Paragraph(
                "Why is it Medicinal?",
                heading_style
            )

        )


        story.append(

            pdf_paragraph(
                why_medicinal,
                "BodyText",
                {
                    "BodyText":
                        body_style
                }
            )

        )


        # ----------------------------------------------------
        # MEDICINAL USES
        # ----------------------------------------------------

        story.append(

            Paragraph(
                "Medicinal Uses",
                heading_style
            )

        )


        uses_list = [

            item.strip()

            for item in str(
                uses
            ).replace(
                "\r",
                ""
            ).split(
                "\n"
            )

            if item.strip()

        ]


        if not uses_list:

            uses_list = ["-"]


        for use in uses_list:

            selected_font = (
                get_pdf_font(use)
            )

            use_style = make_pdf_style(

                "Use_" + selected_font,

                styles["BodyText"],

                selected_font,

                fontSize=10,

                leading=14,

                spaceAfter=6

            )

            story.append(

                Paragraph(

                    "• " + escape(use),

                    use_style

                )

            )


        # ----------------------------------------------------
        # PRECAUTIONS
        # ----------------------------------------------------

        story.append(

            Paragraph(
                "Precautions",
                heading_style
            )

        )


        story.append(

            pdf_paragraph(

                precautions,

                "BodyText",

                {
                    "BodyText":
                        body_style
                }

            )

        )


        # ----------------------------------------------------
        # GRAD-CAM
        # ----------------------------------------------------

        if (
            gradcam_image
            and
            gradcam_image.startswith(
                "data:image"
            )
        ):

            try:

                story.append(
                    Spacer(1, 12)
                )

                story.append(

                    Paragraph(
                        "AI Attention / Grad-CAM",
                        heading_style
                    )

                )

                encoded_part = (
                    gradcam_image.split(
                        ",",
                        1
                    )[1]
                )

                cam_bytes = (
                    base64.b64decode(
                        encoded_part
                    )
                )

                cam_stream = BytesIO(
                    cam_bytes
                )

                cam_image = PDFImage(

                    cam_stream,

                    width=280,

                    height=210,

                    kind="proportional"

                )

                story.append(
                    cam_image
                )

                story.append(
                    Spacer(1, 10)
                )

            except Exception as error:

                print(
                    "Grad-CAM PDF error:",
                    error
                )


        # ----------------------------------------------------
        # IMPORTANT NOTE
        # ----------------------------------------------------

        story.append(
            Spacer(1, 15)
        )


        story.append(

            Paragraph(
                "Important Note",
                heading_style
            )

        )


        story.append(

            Paragraph(

                "This report is generated for "
                "educational and research purposes only. "
                "The information provided should not be "
                "considered a substitute for professional "
                "medical advice.",

                small_style

            )

        )


        # ----------------------------------------------------
        # BUILD PDF
        # ----------------------------------------------------

        doc.build(
            story
        )


        pdf_buffer.seek(0)


        # ----------------------------------------------------
        # SAFE FILE NAME
        # ----------------------------------------------------

        safe_name = "".join(

            char

            if (
                char.isalnum()
                or char in "_-"
            )

            else "_"

            for char in str(
                plant_name
            )

        )


        safe_name = (
            safe_name.strip("_")
            or "Plant"
        )


        # ----------------------------------------------------
        # RETURN PDF
        # ----------------------------------------------------

        return StreamingResponse(

            pdf_buffer,

            media_type="application/pdf",

            headers={

                "Content-Disposition":

                    "attachment; "
                    f'filename="Medicinal_Plant_Report_'
                    f'{safe_name}.pdf"'

            }

        )


    except Exception as error:

        print(
            "PDF generation error:",
            error
        )

        return {

            "success":
                False,

            "error":
                "PDF generation failed: "
                + str(error)

        }


# ============================================================
# RUN SERVER
# ============================================================

if __name__ == "__main__":

    import uvicorn

    uvicorn.run(

        app,

        host="127.0.0.1",

        port=8000

    )

