// ============================================================
// HYBRID QUANTUM MEDICINAL PLANT AI
// FRONTEND JAVASCRIPT
// ============================================================


// ============================================================
// API
// ============================================================

const API_URL = "http://127.0.0.1:8000";

const PREDICT_URL = API_URL + "/predict";

const PDF_URL = API_URL + "/download-report";


// ============================================================
// VARIABLES
// ============================================================

let selectedFile = null;

let cameraStream = null;

let lastData = null;

let currentLanguage = "en";


// ============================================================
// GET ELEMENTS
// ============================================================

const fileInput =
    document.getElementById("fileInput");

const chooseImageButton =
    document.getElementById("chooseImageButton");

const cameraButton =
    document.getElementById("cameraButton");

const cameraSection =
    document.getElementById("cameraSection");

const cameraVideo =
    document.getElementById("cameraVideo");

const cameraCanvas =
    document.getElementById("cameraCanvas");

const captureButton =
    document.getElementById("captureButton");

const closeCameraButton =
    document.getElementById("closeCameraButton");

const previewStep =
    document.getElementById("previewStep");

const imagePreview =
    document.getElementById("imagePreview");

const predictButton =
    document.getElementById("predictButton");

const loadingSection =
    document.getElementById("loadingSection");

const resultSection =
    document.getElementById("resultSection");

const medicinalStep =
    document.getElementById("medicinalStep");

const gradcamSection =
    document.getElementById("gradcamSection");

const reportStep =
    document.getElementById("reportStep");

const plantName =
    document.getElementById("plantName");

const confidence =
    document.getElementById("confidence");

const lowConfidenceWarning =
    document.getElementById("lowConfidenceWarning");

const topPredictions =
    document.getElementById("topPredictions");

const scientificName =
    document.getElementById("scientificName");

const whyMedicinal =
    document.getElementById("whyMedicinal");

const partsUsed =
    document.getElementById("partsUsed");

const usesList =
    document.getElementById("usesList");

const precautionText =
    document.getElementById("precautionText");

const gradcamOriginal =
    document.getElementById("gradcamOriginal");

const gradcamHeatmap =
    document.getElementById("gradcamHeatmap");

const downloadReportButton =
    document.getElementById("downloadReportButton");


// ============================================================
// LANGUAGE BUTTONS
// ============================================================

const langEN =
    document.getElementById("langEN");

const langTE =
    document.getElementById("langTE");

const langHI =
    document.getElementById("langHI");


// ============================================================
// TRANSLATIONS
// ============================================================

const translations = {

    en: {

        brandTitle: "Medicinal Plant AI",

        brandSubtitle:
            "Intelligent Medicinal Plant Classification System",

        navHome: "Home",

        navClassifier: "Classifier",

        navAbout: "About",

        heroBadge:
            "HYBRID QUANTUM AI",

        heroTitleMain:
            "Medicinal Plant",

        heroTitleSpan:
            "Classification",

        heroDescription:
            "Upload a leaf image and identify the medicinal plant using our Hybrid Quantum AI model with EfficientNet-B3.",

        startButton:
            "Start Classification →",

        featurePlants:
            "Plant Categories",

        featureAI:
            "Deep Learning",

        featureQuantum:
            "Quantum Qubits",

        classifierLabel:
            "AI CLASSIFIER",

        classifierTitle:
            "Identify Your Medicinal Plant",

        classifierDescription:
            "Follow the steps below to analyze your plant image.",

        step1Title:
            "Select Plant Image",

        step1Description:
            "Choose an image from your computer or use your camera.",

        uploadTitle:
            "Upload a plant leaf image",

        uploadDescription:
            "JPG, JPEG, PNG or WEBP",

        chooseImage:
            "Choose Image",

        useCamera:
            "Use Camera",

        cameraTitle:
            "Capture Plant Image",

        cameraDescription:
            "Keep the leaf clearly visible inside the camera.",

        captureImage:
            "Capture Image",

        close:
            "Close",

        previewTitle:
            "Preview Image",

        previewDescription:
            "Check the image before starting AI identification.",

        identifyPlant:
            "Identify Plant",

        loadingTitle:
            "Analyzing Plant...",

        loadingDescription:
            "Please wait while the AI model processes your image.",

        loading1:
            "✓ Image Processing",

        loading2:
            "✓ AI Classification",

        loading3:
            "✓ Quantum Analysis",

        resultTitle:
            "Plant Identification Result",

        resultDescription:
            "Result generated by the Hybrid Quantum AI model.",

        identifiedPlant:
            "IDENTIFIED PLANT",

        confidence:
            "CONFIDENCE",

        lowConfidence:
            "The model confidence is low. Please try a clearer plant leaf image.",

        topPredictions:
            "Top Predictions",

        medicinalTitle:
            "Medicinal Information",

        medicinalDescription:
            "Important information about the identified plant.",

        scientificName:
            "Scientific Name",

        partsUsed:
            "Parts Used",

        whyMedicinal:
            "💚 Why is it Medicinal?",

        medicinalUses:
            "💊 Medicinal Uses",

        precautions:
            "⚠️ Precautions",

        noUses:
            "No medicinal uses available.",

        gradcamTitle:
            "AI Explainability – Grad-CAM",

        gradcamDescription:
            "Visual explanation showing which parts of the leaf influenced the AI prediction.",

        originalImage:
            "Original Image",

        heatmap:
            "AI Attention Heatmap",

        reportTitle:
            "Download Plant Report",

        reportDescription:
            "Save the complete plant identification and medicinal information as a PDF.",

        reportBoxTitle:
            "Medicinal Plant Report",

        reportBoxDescription:
            "Includes plant image, plant name, confidence, scientific name, medicinal uses and precautions.",

        downloadPDF:
            "📄 Download PDF Report",

        creatingPDF:
            "Creating PDF...",

        aboutTitle:
            "About the System",

        aboutDescription:
            "This system combines EfficientNet-B3 deep learning with an 8-qubit quantum neural network branch for medicinal plant classification and AI explainability.",

        aboutEfficient:
            "Image Classification",

        aboutQuantum:
            "8-Qubit Processing",

        aboutGradcam:
            "AI Explainability",

        footer:
            "Educational and research purposes only."
    },


    te: {

        brandTitle:
            "ఔషధ మొక్కల AI",

        brandSubtitle:
            "తెలివైన ఔషధ మొక్కల గుర్తింపు వ్యవస్థ",

        navHome:
            "హోమ్",

        navClassifier:
            "గుర్తింపు",

        navAbout:
            "మా గురించి",

        heroBadge:
            "హైబ్రిడ్ క్వాంటమ్ AI",

        heroTitleMain:
            "ఔషధ మొక్కల",

        heroTitleSpan:
            "గుర్తింపు",

        heroDescription:
            "ఆకు చిత్రాన్ని అప్‌లోడ్ చేసి, EfficientNet-B3 తో కూడిన Hybrid Quantum AI మోడల్ ద్వారా ఔషధ మొక్కను గుర్తించండి.",

        startButton:
            "గుర్తింపు ప్రారంభించండి →",

        featurePlants:
            "మొక్కల వర్గాలు",

        featureAI:
            "డీప్ లెర్నింగ్",

        featureQuantum:
            "క్వాంటమ్ క్యూబిట్లు",

        classifierLabel:
            "AI గుర్తింపు",

        classifierTitle:
            "మీ ఔషధ మొక్కను గుర్తించండి",

        classifierDescription:
            "మీ మొక్క చిత్రాన్ని విశ్లేషించడానికి క్రింది దశలను అనుసరించండి.",

        step1Title:
            "మొక్క చిత్రాన్ని ఎంచుకోండి",

        step1Description:
            "మీ కంప్యూటర్ నుండి చిత్రాన్ని ఎంచుకోండి లేదా కెమెరాను ఉపయోగించండి.",

        uploadTitle:
            "మొక్క ఆకు చిత్రాన్ని అప్‌లోడ్ చేయండి",

        uploadDescription:
            "JPG, JPEG, PNG లేదా WEBP",

        chooseImage:
            "చిత్రాన్ని ఎంచుకోండి",

        useCamera:
            "కెమెరా ఉపయోగించండి",

        cameraTitle:
            "మొక్క చిత్రాన్ని క్యాప్చర్ చేయండి",

        cameraDescription:
            "ఆకును కెమెరాలో స్పష్టంగా కనిపించేలా ఉంచండి.",

        captureImage:
            "చిత్రాన్ని క్యాప్చర్ చేయండి",

        close:
            "మూసివేయండి",

        previewTitle:
            "చిత్రాన్ని పరిశీలించండి",

        previewDescription:
            "AI గుర్తింపును ప్రారంభించే ముందు చిత్రాన్ని పరిశీలించండి.",

        identifyPlant:
            "మొక్కను గుర్తించండి",

        loadingTitle:
            "మొక్కను విశ్లేషిస్తోంది...",

        loadingDescription:
            "AI మోడల్ మీ చిత్రాన్ని ప్రాసెస్ చేస్తున్నంత వరకు వేచి ఉండండి.",

        loading1:
            "✓ చిత్ర ప్రాసెసింగ్",

        loading2:
            "✓ AI గుర్తింపు",

        loading3:
            "✓ క్వాంటమ్ విశ్లేషణ",

        resultTitle:
            "మొక్క గుర్తింపు ఫలితం",

        resultDescription:
            "Hybrid Quantum AI మోడల్ ద్వారా రూపొందించిన ఫలితం.",

        identifiedPlant:
            "గుర్తించిన మొక్క",

        confidence:
            "నమ్మక స్థాయి",

        lowConfidence:
            "మోడల్ నమ్మక స్థాయి తక్కువగా ఉంది. మరింత స్పష్టమైన ఆకు చిత్రాన్ని ప్రయత్నించండి.",

        topPredictions:
            "అగ్ర అంచనాలు",

        medicinalTitle:
            "ఔషధ సమాచారం",

        medicinalDescription:
            "గుర్తించిన మొక్కకు సంబంధించిన ముఖ్యమైన సమాచారం.",

        scientificName:
            "శాస్త్రీయ నామం",

        partsUsed:
            "ఉపయోగించే భాగాలు",

        whyMedicinal:
            "💚 ఇది ఔషధ మొక్క ఎందుకు?",

        medicinalUses:
            "💊 ఔషధ ఉపయోగాలు",

        precautions:
            "⚠️ జాగ్రత్తలు",

        noUses:
            "ఔషధ ఉపయోగాల సమాచారం అందుబాటులో లేదు.",

        gradcamTitle:
            "AI వివరణ – Grad-CAM",

        gradcamDescription:
            "మొక్క ఆకు యొక్క ఏ భాగాలు AI అంచనాను ప్రభావితం చేశాయో చూపించే దృశ్య వివరణ.",

        originalImage:
            "అసలు చిత్రం",

        heatmap:
            "AI దృష్టి హీట్‌మ్యాప్",

        reportTitle:
            "మొక్క నివేదికను డౌన్‌లోడ్ చేయండి",

        reportDescription:
            "పూర్తి మొక్క గుర్తింపు మరియు ఔషధ సమాచారాన్ని PDF గా సేవ్ చేయండి.",

        reportBoxTitle:
            "ఔషధ మొక్క నివేదిక",

        reportBoxDescription:
            "మొక్క చిత్రం, మొక్క పేరు, నమ్మక స్థాయి, శాస్త్రీయ నామం, ఔషధ ఉపయోగాలు మరియు జాగ్రత్తలు ఉంటాయి.",

        downloadPDF:
            "📄 PDF నివేదిక డౌన్‌లోడ్",

        creatingPDF:
            "PDF తయారవుతోంది...",

        aboutTitle:
            "వ్యవస్థ గురించి",

        aboutDescription:
            "ఈ వ్యవస్థ EfficientNet-B3 డీప్ లెర్నింగ్‌ను 8-qubit quantum neural network branch తో కలిపి ఔషధ మొక్కల గుర్తింపు మరియు AI వివరణను అందిస్తుంది.",

        aboutEfficient:
            "చిత్ర గుర్తింపు",

        aboutQuantum:
            "8-Qubit ప్రాసెసింగ్",

        aboutGradcam:
            "AI వివరణ",

        footer:
            "విద్యా మరియు పరిశోధనా ప్రయోజనాల కోసం మాత్రమే."
    },


    hi: {

        brandTitle:
            "औषधीय पौधा AI",

        brandSubtitle:
            "बुद्धिमान औषधीय पौधा पहचान प्रणाली",

        navHome:
            "होम",

        navClassifier:
            "पहचान",

        navAbout:
            "हमारे बारे में",

        heroBadge:
            "हाइब्रिड क्वांटम AI",

        heroTitleMain:
            "औषधीय पौधा",

        heroTitleSpan:
            "पहचान",

        heroDescription:
            "पत्ती की तस्वीर अपलोड करें और EfficientNet-B3 आधारित Hybrid Quantum AI मॉडल से औषधीय पौधे की पहचान करें।",

        startButton:
            "पहचान शुरू करें →",

        featurePlants:
            "पौधों की श्रेणियां",

        featureAI:
            "डीप लर्निंग",

        featureQuantum:
            "क्वांटम क्यूबिट्स",

        classifierLabel:
            "AI पहचान",

        classifierTitle:
            "अपने औषधीय पौधे की पहचान करें",

        classifierDescription:
            "अपने पौधे की तस्वीर का विश्लेषण करने के लिए नीचे दिए गए चरणों का पालन करें।",

        step1Title:
            "पौधे की तस्वीर चुनें",

        step1Description:
            "अपने कंप्यूटर से तस्वीर चुनें या कैमरे का उपयोग करें।",

        uploadTitle:
            "पौधे की पत्ती की तस्वीर अपलोड करें",

        uploadDescription:
            "JPG, JPEG, PNG या WEBP",

        chooseImage:
            "तस्वीर चुनें",

        useCamera:
            "कैमरा उपयोग करें",

        cameraTitle:
            "पौधे की तस्वीर कैप्चर करें",

        cameraDescription:
            "पत्ती को कैमरे के अंदर स्पष्ट रूप से दिखाई देने दें।",

        captureImage:
            "तस्वीर कैप्चर करें",

        close:
            "बंद करें",

        previewTitle:
            "तस्वीर देखें",

        previewDescription:
            "AI पहचान शुरू करने से पहले तस्वीर की जांच करें।",

        identifyPlant:
            "पौधे की पहचान करें",

        loadingTitle:
            "पौधे का विश्लेषण हो रहा है...",

        loadingDescription:
            "AI मॉडल आपकी तस्वीर को प्रोसेस कर रहा है, कृपया प्रतीक्षा करें।",

        loading1:
            "✓ इमेज प्रोसेसिंग",

        loading2:
            "✓ AI पहचान",

        loading3:
            "✓ क्वांटम विश्लेषण",

        resultTitle:
            "पौधे की पहचान का परिणाम",

        resultDescription:
            "Hybrid Quantum AI मॉडल द्वारा तैयार परिणाम।",

        identifiedPlant:
            "पहचाना गया पौधा",

        confidence:
            "विश्वसनीयता",

        lowConfidence:
            "मॉडल की विश्वसनीयता कम है। कृपया अधिक स्पष्ट पत्ती की तस्वीर आज़माएं।",

        topPredictions:
            "शीर्ष अनुमान",

        medicinalTitle:
            "औषधीय जानकारी",

        medicinalDescription:
            "पहचाने गए पौधे के बारे में महत्वपूर्ण जानकारी।",

        scientificName:
            "वैज्ञानिक नाम",

        partsUsed:
            "उपयोग किए जाने वाले भाग",

        whyMedicinal:
            "💚 यह औषधीय क्यों है?",

        medicinalUses:
            "💊 औषधीय उपयोग",

        precautions:
            "⚠️ सावधानियां",

        noUses:
            "औषधीय उपयोग की जानकारी उपलब्ध नहीं है।",

        gradcamTitle:
            "AI व्याख्या – Grad-CAM",

        gradcamDescription:
            "पत्ती के किन हिस्सों ने AI के अनुमान को प्रभावित किया, इसका दृश्य विवरण।",

        originalImage:
            "मूल तस्वीर",

        heatmap:
            "AI ध्यान हीटमैप",

        reportTitle:
            "पौधे की रिपोर्ट डाउनलोड करें",

        reportDescription:
            "पौधे की पहचान और औषधीय जानकारी को PDF में सेव करें।",

        reportBoxTitle:
            "औषधीय पौधा रिपोर्ट",

        reportBoxDescription:
            "इसमें पौधे की तस्वीर, नाम, विश्वसनीयता, वैज्ञानिक नाम, औषधीय उपयोग और सावधानियां शामिल हैं।",

        downloadPDF:
            "📄 PDF रिपोर्ट डाउनलोड करें",

        creatingPDF:
            "PDF तैयार हो रही है...",

        aboutTitle:
            "सिस्टम के बारे में",

        aboutDescription:
            "यह प्रणाली EfficientNet-B3 डीप लर्निंग को 8-qubit quantum neural network branch के साथ जोड़कर औषधीय पौधों की पहचान और AI व्याख्या प्रदान करती है।",

        aboutEfficient:
            "इमेज पहचान",

        aboutQuantum:
            "8-Qubit प्रोसेसिंग",

        aboutGradcam:
            "AI व्याख्या",

        footer:
            "केवल शैक्षणिक और अनुसंधान उद्देश्यों के लिए।"
    }

};


// ============================================================
// CHANGE LANGUAGE
// ============================================================

function changeLanguage(lang) {

    if (!translations[lang]) {
        return;
    }

    currentLanguage = lang;

    const t = translations[lang];


    // --------------------------------------------------------
    // ACTIVE BUTTON
    // --------------------------------------------------------

    if (langEN) {
        langEN.classList.toggle(
            "active",
            lang === "en"
        );
    }

    if (langTE) {
        langTE.classList.toggle(
            "active",
            lang === "te"
        );
    }

    if (langHI) {
        langHI.classList.toggle(
            "active",
            lang === "hi"
        );
    }


    // --------------------------------------------------------
    // TEXT HELPER
    // --------------------------------------------------------

    function setText(id, value) {

        const element =
            document.getElementById(id);

        if (element) {
            element.textContent = value;
        }
    }


    // --------------------------------------------------------
    // HEADER
    // --------------------------------------------------------

    setText(
        "brandTitle",
        t.brandTitle
    );

    setText(
        "brandSubtitle",
        t.brandSubtitle
    );

    setText(
        "navHome",
        t.navHome
    );

    setText(
        "navClassifier",
        t.navClassifier
    );

    setText(
        "navAbout",
        t.navAbout
    );


    // --------------------------------------------------------
    // HERO
    // --------------------------------------------------------

    setText(
        "heroBadge",
        t.heroBadge
    );

    const heroTitle =
        document.getElementById("heroTitle");

    if (heroTitle) {

        heroTitle.innerHTML =
            t.heroTitleMain +
            " <span>" +
            t.heroTitleSpan +
            "</span>";
    }

    setText(
        "heroDescription",
        t.heroDescription
    );

    setText(
        "startButton",
        t.startButton
    );


    // --------------------------------------------------------
    // FEATURES
    // --------------------------------------------------------

    setText(
        "featurePlants",
        t.featurePlants
    );

    setText(
        "featureAI",
        t.featureAI
    );

    setText(
        "featureQuantum",
        t.featureQuantum
    );


    // --------------------------------------------------------
    // CLASSIFIER
    // --------------------------------------------------------

    setText(
        "classifierLabel",
        t.classifierLabel
    );

    setText(
        "classifierTitle",
        t.classifierTitle
    );

    setText(
        "classifierDescription",
        t.classifierDescription
    );


    // --------------------------------------------------------
    // STEP 1
    // --------------------------------------------------------

    setText(
        "step1Title",
        t.step1Title
    );

    setText(
        "step1Description",
        t.step1Description
    );

    setText(
        "uploadTitle",
        t.uploadTitle
    );

    setText(
        "uploadDescription",
        t.uploadDescription
    );

    setText(
        "chooseImageText",
        t.chooseImage
    );

    setText(
        "cameraText",
        t.useCamera
    );


    // --------------------------------------------------------
    // CAMERA
    // --------------------------------------------------------

    setText(
        "cameraTitle",
        t.cameraTitle
    );

    setText(
        "cameraDescription",
        t.cameraDescription
    );

    setText(
        "captureText",
        t.captureImage
    );

    setText(
        "closeCameraText",
        t.close
    );


    // --------------------------------------------------------
    // PREVIEW
    // --------------------------------------------------------

    setText(
        "previewTitle",
        t.previewTitle
    );

    setText(
        "previewDescription",
        t.previewDescription
    );

    setText(
        "identifyText",
        t.identifyPlant
    );


    // --------------------------------------------------------
    // LOADING
    // --------------------------------------------------------

    setText(
        "loadingTitle",
        t.loadingTitle
    );

    setText(
        "loadingDescription",
        t.loadingDescription
    );

    setText(
        "loading1",
        t.loading1
    );

    setText(
        "loading2",
        t.loading2
    );

    setText(
        "loading3",
        t.loading3
    );


    // --------------------------------------------------------
    // RESULT
    // --------------------------------------------------------

    setText(
        "resultTitle",
        t.resultTitle
    );

    setText(
        "resultDescription",
        t.resultDescription
    );

    setText(
        "identifiedPlantLabel",
        t.identifiedPlant
    );

    setText(
        "confidenceLabel",
        t.confidence
    );

    setText(
        "lowConfidenceText",
        t.lowConfidence
    );

    setText(
        "topPredictionsTitle",
        t.topPredictions
    );


    // --------------------------------------------------------
    // MEDICINAL INFORMATION
    // --------------------------------------------------------

    setText(
        "medicinalTitle",
        t.medicinalTitle
    );

    setText(
        "medicinalDescription",
        t.medicinalDescription
    );

    setText(
        "scientificNameLabel",
        t.scientificName
    );

    setText(
        "partsUsedLabel",
        t.partsUsed
    );

    setText(
        "whyMedicinalLabel",
        t.whyMedicinal
    );

    setText(
        "medicinalUsesLabel",
        t.medicinalUses
    );

    setText(
        "precautionsLabel",
        t.precautions
    );


    // --------------------------------------------------------
    // GRAD CAM
    // --------------------------------------------------------

    setText(
        "gradcamTitle",
        t.gradcamTitle
    );

    setText(
        "gradcamDescription",
        t.gradcamDescription
    );

    setText(
        "originalImageTitle",
        t.originalImage
    );

    setText(
        "heatmapTitle",
        t.heatmap
    );


    // --------------------------------------------------------
    // REPORT
    // --------------------------------------------------------

    setText(
        "reportTitle",
        t.reportTitle
    );

    setText(
        "reportDescription",
        t.reportDescription
    );

    setText(
        "reportBoxTitle",
        t.reportBoxTitle
    );

    setText(
        "reportBoxDescription",
        t.reportBoxDescription
    );

    setText(
        "downloadText",
        t.downloadPDF
    );


    // --------------------------------------------------------
    // ABOUT
    // --------------------------------------------------------

    setText(
        "aboutTitle",
        t.aboutTitle
    );

    setText(
        "aboutDescription",
        t.aboutDescription
    );

    setText(
        "aboutEfficient",
        t.aboutEfficient
    );

    setText(
        "aboutQuantum",
        t.aboutQuantum
    );

    setText(
        "aboutGradcam",
        t.aboutGradcam
    );


    // --------------------------------------------------------
    // FOOTER
    // --------------------------------------------------------

    setText(
        "footerText",
        t.footer
    );


    // --------------------------------------------------------
    // UPDATE EXISTING RESULT
    // --------------------------------------------------------

    if (lastData) {

        displayResult(
            lastData
        );
    }

}


// ============================================================
// LANGUAGE EVENTS
// ============================================================

if (langEN) {

    langEN.addEventListener(
        "click",
        function () {
            changeLanguage("en");
        }
    );

}


if (langTE) {

    langTE.addEventListener(
        "click",
        function () {
            changeLanguage("te");
        }
    );

}


if (langHI) {

    langHI.addEventListener(
        "click",
        function () {
            changeLanguage("hi");
        }
    );

}


// ============================================================
// CHOOSE IMAGE
// ============================================================

if (
    chooseImageButton &&
    fileInput
) {

    chooseImageButton.addEventListener(
        "click",
        function () {
            fileInput.click();
        }
    );

}


// ============================================================
// IMAGE SELECT
// ============================================================

if (fileInput) {

    fileInput.addEventListener(
        "change",
        function (event) {

            const file =
                event.target.files[0];

            if (!file) {
                return;
            }


            const allowedTypes = [
                "image/jpeg",
                "image/jpg",
                "image/png",
                "image/webp"
            ];


            if (
                !allowedTypes.includes(
                    file.type
                )
            ) {

                alert(
                    "Please select JPG, JPEG, PNG or WEBP image."
                );

                fileInput.value = "";

                selectedFile = null;

                return;
            }


            selectedFile = file;


            showImagePreview(
                file
            );


            if (previewStep) {

                previewStep.classList.remove(
                    "hidden"
                );
            }


            hideResults();


            scrollToElement(
                previewStep
            );

        }
    );

}


// ============================================================
// SHOW IMAGE PREVIEW
// ============================================================

function showImagePreview(file) {

    if (!imagePreview) {
        return;
    }


    const reader =
        new FileReader();


    reader.onload =
        function (event) {

            imagePreview.src =
                event.target.result;

        };


    reader.onerror =
        function () {

            alert(
                "Unable to preview image."
            );

        };


    reader.readAsDataURL(
        file
    );

}


// ============================================================
// CAMERA BUTTON
// ============================================================

if (cameraButton) {

    cameraButton.addEventListener(
        "click",
        startCamera
    );

}


// ============================================================
// START CAMERA
// ============================================================

async function startCamera() {

    try {

        if (
            !navigator.mediaDevices ||
            !navigator.mediaDevices.getUserMedia
        ) {

            alert(
                "Camera is not supported by this browser."
            );

            return;
        }


        cameraStream =
            await navigator.mediaDevices.getUserMedia({

                video: {
                    facingMode: {
                        ideal: "environment"
                    }
                },

                audio: false

            });


        if (cameraVideo) {

            cameraVideo.srcObject =
                cameraStream;
        }


        if (cameraSection) {

            cameraSection.classList.remove(
                "hidden"
            );
        }


        scrollToElement(
            cameraSection
        );

    }

    catch (error) {

        console.error(
            "Camera error:",
            error
        );


        alert(
            "Camera access failed. Please allow camera permission."
        );

    }

}


// ============================================================
// CAPTURE IMAGE
// ============================================================

if (captureButton) {

    captureButton.addEventListener(
        "click",
        captureImage
    );

}


function captureImage() {

    if (
        !cameraVideo ||
        !cameraCanvas
    ) {

        return;
    }


    if (!cameraStream) {

        alert(
            "Camera is not active."
        );

        return;
    }


    const width =
        cameraVideo.videoWidth;

    const height =
        cameraVideo.videoHeight;


    if (!width || !height) {

        alert(
            "Camera is not ready. Please wait."
        );

        return;
    }


    cameraCanvas.width =
        width;

    cameraCanvas.height =
        height;


    const context =
        cameraCanvas.getContext(
            "2d"
        );


    context.drawImage(
        cameraVideo,
        0,
        0,
        width,
        height
    );


    cameraCanvas.toBlob(

        function (blob) {

            if (!blob) {

                alert(
                    "Unable to capture image."
                );

                return;
            }


            selectedFile =
                new File(

                    [blob],

                    "captured_plant.jpg",

                    {
                        type:
                            "image/jpeg"
                    }

                );


            const imageURL =
                URL.createObjectURL(
                    selectedFile
                );


            if (imagePreview) {

                imagePreview.src =
                    imageURL;
            }


            stopCamera();


            if (previewStep) {

                previewStep.classList.remove(
                    "hidden"
                );
            }


            hideResults();


            scrollToElement(
                previewStep
            );

        },

        "image/jpeg",

        0.95

    );

}


// ============================================================
// CLOSE CAMERA
// ============================================================

if (closeCameraButton) {

    closeCameraButton.addEventListener(
        "click",
        stopCamera
    );

}


// ============================================================
// STOP CAMERA
// ============================================================

function stopCamera() {

    if (cameraStream) {

        cameraStream
            .getTracks()
            .forEach(
                function (track) {
                    track.stop();
                }
            );

        cameraStream = null;
    }


    if (cameraVideo) {

        cameraVideo.srcObject =
            null;
    }


    if (cameraSection) {

        cameraSection.classList.add(
            "hidden"
        );
    }

}


// ============================================================
// PREDICT BUTTON
// ============================================================

if (predictButton) {

    predictButton.addEventListener(
        "click",
        predictPlant
    );

}


// ============================================================
// PREDICT PLANT
// ============================================================

async function predictPlant() {

    if (!selectedFile) {

        alert(
            "Please select or capture a plant image first."
        );

        return;
    }


    if (previewStep) {

        previewStep.classList.add(
            "hidden"
        );
    }


    if (loadingSection) {

        loadingSection.classList.remove(
            "hidden"
        );
    }


    scrollToElement(
        loadingSection
    );


    try {

        const formData =
            new FormData();


        formData.append(
            "file",
            selectedFile
        );


        console.log(
            "Sending image to backend..."
        );


        const response =
            await fetch(
                PREDICT_URL,
                {
                    method: "POST",
                    body: formData
                }
            );


        if (!response.ok) {

            throw new Error(
                "Backend returned status " +
                response.status
            );

        }


        const data =
            await response.json();


        console.log(
            "Backend response:",
            data
        );


        if (!data.success) {

            alert(
                data.error ||
                "Plant prediction failed."
            );

            return;
        }


        lastData =
            data;


        displayResult(
            data
        );

    }

    catch (error) {

        console.error(
            "Prediction error:",
            error
        );


        alert(
            "Unable to identify the plant.\n\n" +
            "Please make sure FastAPI backend is running."
        );


        if (previewStep) {

            previewStep.classList.remove(
                "hidden"
            );
        }

    }

    finally {

        if (loadingSection) {

            loadingSection.classList.add(
                "hidden"
            );
        }

    }

}


// ============================================================
// GET LOCALIZED PLANT NAME
// ============================================================

function getLocalizedPlantName(
    plant,
    info
) {

    if (!info) {
        return plant;
    }


    if (currentLanguage === "te") {

        return (
            info.telugu_name ||
            plant
        );

    }


    if (currentLanguage === "hi") {

        return (
            info.hindi_name ||
            plant
        );

    }


    return plant;

}


// ============================================================
// GET LOCALIZED USES
// ============================================================

function getLocalizedUses(info) {

    if (!info) {
        return [];
    }


    let uses = [];


    if (currentLanguage === "te") {

        uses =
            info.uses_te ||
            info.uses ||
            [];

    }

    else if (currentLanguage === "hi") {

        uses =
            info.uses_hi ||
            info.uses ||
            [];

    }

    else {

        uses =
            info.uses ||
            [];

    }


    if (!Array.isArray(uses)) {

        uses = [
            uses
        ];

    }


    return uses;

}


// ============================================================
// DISPLAY RESULT
// ============================================================

function displayResult(data) {

    const prediction =
        data.prediction || {};


    const plant =
        prediction.plant ||
        "Unknown Plant";


    const score =
        Number(
            prediction.confidence || 0
        );


    const info =
        data.medicinal_info || {};


    // --------------------------------------------------------
    // PLANT NAME
    // --------------------------------------------------------

    if (plantName) {

        plantName.textContent =
            getLocalizedPlantName(
                plant,
                info
            );

    }


    // --------------------------------------------------------
    // CONFIDENCE
    // --------------------------------------------------------

    if (confidence) {

        confidence.textContent =
            score.toFixed(2) +
            "%";

    }


    // --------------------------------------------------------
    // LOW CONFIDENCE
    // --------------------------------------------------------

    if (lowConfidenceWarning) {

        if (score < 70) {

            lowConfidenceWarning.classList.remove(
                "hidden"
            );

        }

        else {

            lowConfidenceWarning.classList.add(
                "hidden"
            );

        }

    }


    // --------------------------------------------------------
    // TOP PREDICTIONS
    // --------------------------------------------------------

    displayTopPredictions(
        data.top_5_predictions || []
    );


    // --------------------------------------------------------
    // MEDICINAL INFO
    // --------------------------------------------------------

    displayMedicinalInfo(
        info
    );


    // --------------------------------------------------------
    // GRAD CAM
    // --------------------------------------------------------

    displayGradCAM(
        data
    );


    // --------------------------------------------------------
    // SHOW SECTIONS
    // --------------------------------------------------------

    if (resultSection) {

        resultSection.classList.remove(
            "hidden"
        );

    }


    if (medicinalStep) {

        medicinalStep.classList.remove(
            "hidden"
        );

    }


    if (gradcamSection) {

        gradcamSection.classList.remove(
            "hidden"
        );

    }


    if (reportStep) {

        reportStep.classList.remove(
            "hidden"
        );

    }


    setTimeout(
        function () {

            scrollToElement(
                resultSection
            );

        },
        300
    );

}


// ============================================================
// TOP 5 PREDICTIONS
// ============================================================

function displayTopPredictions(
    predictions
) {

    if (!topPredictions) {
        return;
    }


    topPredictions.innerHTML =
        "";


    if (
        !predictions ||
        predictions.length === 0
    ) {

        topPredictions.innerHTML =
            "<p>No prediction details available.</p>";

        return;
    }


    predictions.forEach(
        function (item, index) {

            const row =
                document.createElement(
                    "div"
                );


            row.className =
                "prediction-row";


            const name =
                document.createElement(
                    "span"
                );


            let predictionName =
                item.plant ||
                "Unknown";


            // Translate if medicinal_info
            // belongs to the prediction.
            if (
                lastData &&
                lastData.medicinal_info &&
                index === 0
            ) {

                predictionName =
                    getLocalizedPlantName(
                        predictionName,
                        lastData.medicinal_info
                    );

            }


            name.textContent =
                (index + 1) +
                ". " +
                predictionName;


            const score =
                document.createElement(
                    "strong"
                );


            score.textContent =
                Number(
                    item.confidence || 0
                ).toFixed(2) +
                "%";


            row.appendChild(
                name
            );


            row.appendChild(
                score
            );


            topPredictions.appendChild(
                row
            );

        }
    );

}


// ============================================================
// MEDICINAL INFORMATION
// ============================================================

function displayMedicinalInfo(
    info
) {

    if (!info) {
        info = {};
    }


    // --------------------------------------------------------
    // SCIENTIFIC NAME
    // --------------------------------------------------------

    if (scientificName) {

        scientificName.textContent =
            info.scientific_name ||
            "-";

    }


    // --------------------------------------------------------
    // WHY MEDICINAL
    // --------------------------------------------------------

    if (whyMedicinal) {

        whyMedicinal.textContent =
            info.why_medicinal ||
            "-";

    }


    // --------------------------------------------------------
    // PARTS USED
    // --------------------------------------------------------

    if (partsUsed) {

        partsUsed.textContent =
            info.parts_used ||
            "-";

    }


    // --------------------------------------------------------
    // PRECAUTIONS
    // --------------------------------------------------------

    if (precautionText) {

        precautionText.textContent =
            info.precautions ||
            "-";

    }


    // --------------------------------------------------------
    // USES
    // --------------------------------------------------------

    if (!usesList) {
        return;
    }


    usesList.innerHTML =
        "";


    const uses =
        getLocalizedUses(
            info
        );


    if (uses.length === 0) {

        const li =
            document.createElement(
                "li"
            );


        li.textContent =
            translations[
                currentLanguage
            ].noUses;


        usesList.appendChild(
            li
        );

        return;
    }


    uses.forEach(
        function (use) {

            const li =
                document.createElement(
                    "li"
                );


            li.textContent =
                use;


            usesList.appendChild(
                li
            );

        }
    );

}


// ============================================================
// GRAD-CAM
// ============================================================

function displayGradCAM(
    data
) {

    if (
        selectedFile &&
        gradcamOriginal
    ) {

        const reader =
            new FileReader();


        reader.onload =
            function (event) {

                gradcamOriginal.src =
                    event.target.result;

            };


        reader.readAsDataURL(
            selectedFile
        );

    }


    if (!gradcamHeatmap) {
        return;
    }


    if (
        data.gradcam_available &&
        data.gradcam_image
    ) {

        gradcamHeatmap.src =
            data.gradcam_image;


        gradcamHeatmap.style.display =
            "block";

    }

    else {

        gradcamHeatmap.style.display =
            "none";

    }

}


// ============================================================
// HIDE RESULTS
// ============================================================

function hideResults() {

    lastData = null;


    if (resultSection) {

        resultSection.classList.add(
            "hidden"
        );

    }


    if (medicinalStep) {

        medicinalStep.classList.add(
            "hidden"
        );

    }


    if (gradcamSection) {

        gradcamSection.classList.add(
            "hidden"
        );

    }


    if (reportStep) {

        reportStep.classList.add(
            "hidden"
        );

    }


    if (lowConfidenceWarning) {

        lowConfidenceWarning.classList.add(
            "hidden"
        );

    }

}


// ============================================================
// SCROLL
// ============================================================

function scrollToElement(
    element
) {

    if (!element) {
        return;
    }


    setTimeout(
        function () {

            element.scrollIntoView({

                behavior: "smooth",

                block: "center"

            });

        },
        100
    );

}


// ============================================================
// FILE TO DATA URL
// ============================================================

function fileToDataURL(
    file
) {

    return new Promise(
        function (resolve, reject) {

            const reader =
                new FileReader();


            reader.onload =
                function () {

                    resolve(
                        reader.result
                    );

                };


            reader.onerror =
                function () {

                    reject(
                        new Error(
                            "Unable to read image."
                        )
                    );

                };


            reader.readAsDataURL(
                file
            );

        }
    );

}


// ============================================================
// DOWNLOAD PDF BUTTON
// ============================================================

if (downloadReportButton) {

    downloadReportButton.addEventListener(
        "click",
        downloadPDFReport
    );

}


// ============================================================
// DOWNLOAD PDF REPORT
// ============================================================

async function downloadPDFReport() {

    if (!selectedFile) {

        alert(
            "Please select a plant image first."
        );

        return;
    }


    if (!lastData) {

        alert(
            "Please identify the plant first."
        );

        return;
    }


    try {

        // ----------------------------------------------------
        // BUTTON LOADING
        // ----------------------------------------------------

        if (downloadReportButton) {

            downloadReportButton.disabled =
                true;


            downloadReportButton.querySelector(
                "#downloadText"
            );

            const textElement =
                document.getElementById(
                    "downloadText"
                );

            if (textElement) {

                textElement.textContent =
                    translations[
                        currentLanguage
                    ].creatingPDF;

            }

        }


        // ----------------------------------------------------
        // DATA
        // ----------------------------------------------------

        const prediction =
            lastData.prediction || {};


        const info =
            lastData.medicinal_info || {};


        const plant =
            prediction.plant ||
            "Unknown Plant";


        const score =
            Number(
                prediction.confidence || 0
            );


        // ----------------------------------------------------
        // MEDICINAL USES
        // ----------------------------------------------------

        let uses =
            getLocalizedUses(
                info
            );


        const usesText =
            uses.join("\n");


        // ----------------------------------------------------
        // LOCALIZED PLANT NAME
        // ----------------------------------------------------

        const localizedPlant =
            getLocalizedPlantName(
                plant,
                info
            );


        // ----------------------------------------------------
        // FORM DATA
        // ----------------------------------------------------

        const formData =
            new FormData();


        formData.append(
            "file",
            selectedFile
        );


        formData.append(
            "plant_name",
            localizedPlant
        );


        formData.append(
            "confidence",
            String(score)
        );


        formData.append(
            "scientific_name",
            info.scientific_name ||
            "-"
        );


        formData.append(
            "why_medicinal",
            info.why_medicinal ||
            "-"
        );


        formData.append(
            "parts_used",
            info.parts_used ||
            "-"
        );


        formData.append(
            "uses",
            usesText ||
            "-"
        );


        formData.append(
            "precautions",
            info.precautions ||
            "-"
        );


        // ----------------------------------------------------
        // SEND TO BACKEND
        // ----------------------------------------------------

        console.log(
            "Creating PDF..."
        );


        const response =
            await fetch(

                PDF_URL,

                {
                    method: "POST",
                    body: formData
                }

            );


        if (!response.ok) {

            throw new Error(
                "PDF server error: " +
                response.status
            );

        }


        // ----------------------------------------------------
        // GET PDF
        // ----------------------------------------------------

        const blob =
            await response.blob();


        if (blob.size === 0) {

            throw new Error(
                "Empty PDF received."
            );

        }


        // ----------------------------------------------------
        // CREATE DOWNLOAD URL
        // ----------------------------------------------------

        const url =
            window.URL.createObjectURL(
                blob
            );


        // ----------------------------------------------------
        // FILE NAME
        // ----------------------------------------------------

        const safeName =
            plant
                .replace(
                    /[^a-zA-Z0-9_-]/g,
                    "_"
                )
                .replace(
                    /_+/g,
                    "_"
                );


        const fileName =
            "Medicinal_Plant_Report_" +
            (
                safeName ||
                "Plant"
            ) +
            ".pdf";


        // ----------------------------------------------------
        // DOWNLOAD
        // ----------------------------------------------------

        const link =
            document.createElement(
                "a"
            );


        link.href =
            url;


        link.download =
            fileName;


        document.body.appendChild(
            link
        );


        link.click();


        document.body.removeChild(
            link
        );


        // ----------------------------------------------------
        // CLEAN URL
        // ----------------------------------------------------

        setTimeout(
            function () {

                window.URL.revokeObjectURL(
                    url
                );

            },
            1000
        );


        console.log(
            "PDF downloaded:",
            fileName
        );

    }

    catch (error) {

        console.error(
            "PDF error:",
            error
        );


        alert(
            "PDF creation failed.\n\n" +
            "Please make sure backend is running.\n\n" +
            error.message
        );

    }

    finally {

        if (downloadReportButton) {

            downloadReportButton.disabled =
                false;


            const textElement =
                document.getElementById(
                    "downloadText"
                );

            if (textElement) {

                textElement.textContent =
                    translations[
                        currentLanguage
                    ].downloadPDF;

            }

        }

    }

}


// ============================================================
// PAGE LOAD
// ============================================================

console.log(
    "🌿 Hybrid Quantum Medicinal Plant AI loaded successfully."
);
