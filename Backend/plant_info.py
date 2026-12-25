"""
============================================================
MEDICINAL PLANT INFORMATION DATABASE
============================================================
Static reference data for the 40 plant classes predicted by
the Hybrid Quantum EfficientNet-B3 model.

For each plant we store:
    - scientific_name : Latin/botanical name
    - why_medicinal    : short explanation of why it is
                         considered a medicinal plant
    - parts_used       : which part(s) of the plant are used
    - uses             : list of common traditional/medicinal uses (English)
    - precautions      : short safety note

    Multi-language additions:
    - telugu_name      : common Telugu name of the plant
    - hindi_name       : common Hindi name of the plant
    - uses_te          : list of common uses, translated to Telugu
    - uses_hi          : list of common uses, translated to Hindi

NOTE: This information is for general educational purposes only
and is NOT a substitute for professional medical advice. Regional/
folk plant names can vary by district and dialect; the Telugu and
Hindi names given here are the most common ones used in everyday
speech and traditional medicine references.
"""

PLANT_INFO = {

    "Aloevera": {
        "scientific_name": "Aloe vera",
        "why_medicinal": "The gel inside its thick leaves is rich in vitamins, enzymes and antioxidants that soothe and heal skin and support digestion.",
        "parts_used": "Leaf gel",
        "uses": [
            "Soothes burns, cuts and sunburn",
            "Moisturizes skin and treats acne",
            "Helps relieve constipation",
            "Used in hair care for scalp health"
        ],
        "precautions": "Oral use in large amounts may cause stomach upset; avoid during pregnancy.",
        "telugu_name": "కలబంద",
        "hindi_name": "घृतकुमारी (एलोवेरा)",
        "uses_te": [
            "కాలిన గాయాలు, కోతలు మరియు ఎండ దెబ్బను ఉపశమింపజేస్తుంది",
            "చర్మానికి తేమనిస్తుంది మరియు మొటిమలను తగ్గిస్తుంది",
            "మలబద్ధకం నుండి ఉపశమనం కలిగిస్తుంది",
            "తలకు, జుట్టు ఆరోగ్యానికి వాడతారు"
        ],
        "uses_hi": [
            "जलन, कट और धूप की जलन को शांत करता है",
            "त्वचा को नमी देता है और मुहांसों को कम करता है",
            "कब्ज से राहत दिलाने में मदद करता है",
            "बालों की देखभाल और स्कैल्प के स्वास्थ्य के लिए उपयोग होता है"
        ]
    },

    "Amla": {
        "scientific_name": "Phyllanthus emblica (Indian Gooseberry)",
        "why_medicinal": "Extremely high in Vitamin C and antioxidants, making it a cornerstone of Ayurvedic immune-boosting remedies.",
        "parts_used": "Fruit",
        "uses": [
            "Boosts immunity",
            "Improves digestion",
            "Promotes hair growth and reduces hair fall",
            "Helps control blood sugar levels"
        ],
        "precautions": "Excess intake may cause acidity in sensitive individuals.",
        "telugu_name": "ఉసిరికాయ",
        "hindi_name": "आंवला",
        "uses_te": [
            "రోగనిరోధక శక్తిని పెంచుతుంది",
            "జీర్ణక్రియను మెరుగుపరుస్తుంది",
            "జుట్టు పెరుగుదలను ప్రోత్సహిస్తుంది, జుట్టు రాలడాన్ని తగ్గిస్తుంది",
            "రక్తంలో చక్కెర స్థాయిలను నియంత్రించడంలో సహాయపడుతుంది"
        ],
        "uses_hi": [
            "रोग प्रतिरोधक क्षमता बढ़ाता है",
            "पाचन क्रिया को बेहतर बनाता है",
            "बालों की वृद्धि को बढ़ावा देता है और बाल झड़ना कम करता है",
            "रक्त शर्करा के स्तर को नियंत्रित करने में मदद करता है"
        ]
    },

    "Amruta_Balli": {
        "scientific_name": "Tinospora cordifolia (Guduchi/Giloy)",
        "why_medicinal": "Known as 'Amrit' (nectar) in Ayurveda for its powerful immunomodulatory and anti-inflammatory compounds.",
        "parts_used": "Stem, leaves",
        "uses": [
            "Boosts immunity",
            "Reduces fever (used in dengue/malaria recovery)",
            "Anti-inflammatory and antioxidant",
            "Helps manage diabetes"
        ],
        "precautions": "Avoid in autoimmune conditions and during pregnancy unless supervised.",
        "telugu_name": "తిప్పతీగ",
        "hindi_name": "गिलोय",
        "uses_te": [
            "రోగనిరోధక శక్తిని పెంచుతుంది",
            "జ్వరాన్ని తగ్గిస్తుంది (డెంగ్యూ/మలేరియా కోలుకోవడంలో వాడతారు)",
            "వాపు నివారణ మరియు యాంటీఆక్సిడెంట్ గుణాలు",
            "మధుమేహాన్ని నియంత్రించడంలో సహాయపడుతుంది"
        ],
        "uses_hi": [
            "रोग प्रतिरोधक क्षमता बढ़ाता है",
            "बुखार को कम करता है (डेंगू/मलेरिया से ठीक होने में उपयोगी)",
            "सूजनरोधी और एंटीऑक्सीडेंट गुण",
            "मधुमेह को नियंत्रित करने में मदद करता है"
        ]
    },

    "Arali": {
        "scientific_name": "Nerium oleander",
        "why_medicinal": "Contains cardiac glycosides used in traditional medicine in extremely small, controlled doses.",
        "parts_used": "Leaves, bark (used only under expert supervision)",
        "uses": [
            "Traditionally used for skin conditions (external only)",
            "Used in some traditional heart tonics (highly controlled)",
        ],
        "precautions": "HIGHLY TOXIC if ingested. All parts are poisonous — never self-medicate.",
        "telugu_name": "గన్నేరు",
        "hindi_name": "कनेर",
        "uses_te": [
            "చర్మ సమస్యలకు సాంప్రదాయకంగా వాడతారు (బాహ్యంగా మాత్రమే)",
            "కొన్ని సాంప్రదాయ గుండె టానిక్‌లలో వాడతారు (అత్యంత నియంత్రిత మోతాదులో)"
        ],
        "uses_hi": [
            "त्वचा संबंधी समस्याओं के लिए पारंपरिक रूप से उपयोग (केवल बाहरी उपयोग)",
            "कुछ पारंपरिक हृदय टॉनिक में उपयोग (अत्यंत नियंत्रित मात्रा में)"
        ]
    },

    "Ashoka": {
        "scientific_name": "Saraca asoca",
        "why_medicinal": "Bark contains tannins and flavonoids traditionally used to support female reproductive health.",
        "parts_used": "Bark",
        "uses": [
            "Used for menstrual disorders",
            "Uterine tonic in Ayurveda",
            "Anti-inflammatory properties"
        ],
        "precautions": "Should be used under Ayurvedic practitioner guidance.",
        "telugu_name": "అశోక వృక్షం",
        "hindi_name": "अशोक",
        "uses_te": [
            "ఋతు సంబంధిత సమస్యలకు వాడతారు",
            "ఆయుర్వేదంలో గర్భాశయ టానిక్‌గా వాడతారు",
            "వాపు నివారణ గుణాలు కలిగి ఉంటుంది"
        ],
        "uses_hi": [
            "मासिक धर्म संबंधी विकारों के लिए उपयोग",
            "आयुर्वेद में गर्भाशय टॉनिक के रूप में उपयोग",
            "सूजनरोधी गुण"
        ]
    },

    "Ashwagandha": {
        "scientific_name": "Withania somnifera",
        "why_medicinal": "An adaptogenic herb whose root contains withanolides that help the body manage stress.",
        "parts_used": "Root",
        "uses": [
            "Reduces stress and anxiety",
            "Improves energy and stamina",
            "Supports better sleep",
            "May improve muscle strength"
        ],
        "precautions": "Avoid in hyperthyroidism and during pregnancy; may interact with sedatives.",
        "telugu_name": "అశ్వగంధ",
        "hindi_name": "अश्वगंधा",
        "uses_te": [
            "ఒత్తిడి మరియు ఆందోళనను తగ్గిస్తుంది",
            "శక్తి మరియు సహనశక్తిని మెరుగుపరుస్తుంది",
            "మంచి నిద్రకు తోడ్పడుతుంది",
            "కండరాల బలాన్ని మెరుగుపరచవచ్చు"
        ],
        "uses_hi": [
            "तनाव और चिंता को कम करता है",
            "ऊर्जा और सहनशक्ति में सुधार करता है",
            "बेहतर नींद में सहायक",
            "मांसपेशियों की ताकत बढ़ा सकता है"
        ]
    },

    "Avacado": {
        "scientific_name": "Persea americana",
        "why_medicinal": "Rich in healthy monounsaturated fats, vitamins E and K, supporting heart and skin health.",
        "parts_used": "Fruit, leaves (traditional use)",
        "uses": [
            "Supports heart health",
            "Moisturizes skin and hair",
            "Rich source of healthy fats and fiber",
            "Leaf tea traditionally used for digestion"
        ],
        "precautions": "Seeds and leaves in large quantities may be toxic to pets; fruit is safe for humans.",
        "telugu_name": "అవకాడో",
        "hindi_name": "एवोकाडो",
        "uses_te": [
            "గుండె ఆరోగ్యానికి తోడ్పడుతుంది",
            "చర్మం మరియు జుట్టుకు తేమనిస్తుంది",
            "ఆరోగ్యకరమైన కొవ్వులు మరియు ఫైబర్ యొక్క గొప్ప మూలం",
            "ఆకుల టీని జీర్ణక్రియ కోసం సాంప్రదాయకంగా వాడతారు"
        ],
        "uses_hi": [
            "हृदय स्वास्थ्य के लिए सहायक",
            "त्वचा और बालों को नमी देता है",
            "स्वस्थ वसा और फाइबर का समृद्ध स्रोत",
            "पत्तियों की चाय पारंपरिक रूप से पाचन के लिए उपयोग होती है"
        ]
    },

    "Bamboo": {
        "scientific_name": "Bambusa vulgaris",
        "why_medicinal": "Bamboo leaves and shoots contain silica and antioxidants used in traditional remedies.",
        "parts_used": "Leaves, shoots",
        "uses": [
            "Traditionally used for respiratory issues",
            "Anti-inflammatory properties",
            "Used in wound healing preparations"
        ],
        "precautions": "Raw shoots contain cyanogenic compounds; must be cooked before consumption.",
        "telugu_name": "వెదురు",
        "hindi_name": "बांस",
        "uses_te": [
            "శ్వాసకోశ సమస్యలకు సాంప్రదాయకంగా వాడతారు",
            "వాపు నివారణ గుణాలు",
            "గాయం మానడానికి తయారీలలో వాడతారు"
        ],
        "uses_hi": [
            "श्वसन संबंधी समस्याओं के लिए पारंपरिक रूप से उपयोग",
            "सूजनरोधी गुण",
            "घाव भरने की तैयारियों में उपयोग"
        ]
    },

    "Basale": {
        "scientific_name": "Basella alba (Malabar Spinach)",
        "why_medicinal": "A nutrient-dense leafy green rich in iron, vitamin A and antioxidants.",
        "parts_used": "Leaves",
        "uses": [
            "Helps treat anemia (rich in iron)",
            "Improves digestion",
            "Used for mouth ulcers",
            "Cooling effect used in traditional remedies for constipation"
        ],
        "precautions": "Generally safe; wash thoroughly before use.",
        "telugu_name": "బచ్చలికూర",
        "hindi_name": "पोई साग",
        "uses_te": [
            "రక్తహీనతను నయం చేయడంలో సహాయపడుతుంది (ఐరన్ అధికంగా ఉంటుంది)",
            "జీర్ణక్రియను మెరుగుపరుస్తుంది",
            "నోటి పుండ్లకు వాడతారు",
            "మలబద్ధకానికి సాంప్రదాయ చికిత్సలలో చల్లదనాన్ని ఇచ్చే గుణం వాడతారు"
        ],
        "uses_hi": [
            "एनीमिया के इलाज में मदद करता है (आयरन से भरपूर)",
            "पाचन में सुधार करता है",
            "मुंह के छालों के लिए उपयोग",
            "कब्ज के पारंपरिक उपचार में ठंडक देने वाला प्रभाव"
        ]
    },

    "Betel": {
        "scientific_name": "Piper betle",
        "why_medicinal": "Leaves contain essential oils with antiseptic and digestive properties.",
        "parts_used": "Leaves",
        "uses": [
            "Aids digestion after meals",
            "Used as an antiseptic for minor wounds",
            "Traditionally used for cough and cold relief",
            "Used in oral hygiene practices"
        ],
        "precautions": "Chewing betel leaf with tobacco/areca nut is harmful; use plain leaf only for remedies.",
        "telugu_name": "తమలపాకు",
        "hindi_name": "पान का पत्ता",
        "uses_te": [
            "భోజనం తర్వాత జీర్ణక్రియకు సహాయపడుతుంది",
            "చిన్న గాయాలకు క్రిమిసంహారకంగా వాడతారు",
            "దగ్గు మరియు జలుబు ఉపశమనానికి సాంప్రదాయకంగా వాడతారు",
            "నోటి పరిశుభ్రత పద్ధతులలో వాడతారు"
        ],
        "uses_hi": [
            "भोजन के बाद पाचन में मदद करता है",
            "छोटे घावों के लिए एंटीसेप्टिक के रूप में उपयोग",
            "खांसी और जुकाम से राहत के लिए पारंपरिक रूप से उपयोग",
            "मौखिक स्वच्छता में उपयोग"
        ]
    },

    "Betel_Nut": {
        "scientific_name": "Areca catechu",
        "why_medicinal": "Traditionally used in small amounts for digestive stimulation, though modern research links regular use to health risks.",
        "parts_used": "Nut/seed",
        "uses": [
            "Traditionally used as a mild digestive stimulant",
            "Used in some traditional deworming preparations"
        ],
        "precautions": "Regular chewing is strongly linked to oral cancer; not recommended for regular use.",
        "telugu_name": "వక్క (పోక)",
        "hindi_name": "सुपारी",
        "uses_te": [
            "తేలికపాటి జీర్ణ ఉత్తేజకంగా సాంప్రదాయకంగా వాడతారు",
            "కొన్ని సాంప్రదాయ నట్టల నివారణ తయారీలలో వాడతారు"
        ],
        "uses_hi": [
            "हल्के पाचन उत्तेजक के रूप में पारंपरिक रूप से उपयोग",
            "कुछ पारंपरिक कृमिनाशक तैयारियों में उपयोग"
        ]
    },

    "Brahmi": {
        "scientific_name": "Bacopa monnieri",
        "why_medicinal": "Contains bacosides that support memory, cognition and nerve function.",
        "parts_used": "Whole plant/leaves",
        "uses": [
            "Improves memory and concentration",
            "Reduces anxiety and stress",
            "Used in Ayurvedic brain tonics",
            "Supports healthy hair growth"
        ],
        "precautions": "May cause mild stomach upset; avoid excessive doses.",
        "telugu_name": "సరస్వతి ఆకు (బ్రాహ్మి)",
        "hindi_name": "ब्राह्मी",
        "uses_te": [
            "జ్ఞాపకశక్తి మరియు ఏకాగ్రతను మెరుగుపరుస్తుంది",
            "ఆందోళన మరియు ఒత్తిడిని తగ్గిస్తుంది",
            "ఆయుర్వేద మెదడు టానిక్‌లలో వాడతారు",
            "ఆరోగ్యకరమైన జుట్టు పెరుగుదలకు తోడ్పడుతుంది"
        ],
        "uses_hi": [
            "स्मरण शक्ति और एकाग्रता में सुधार करता है",
            "चिंता और तनाव को कम करता है",
            "आयुर्वेदिक मस्तिष्क टॉनिक में उपयोग",
            "स्वस्थ बालों की वृद्धि में सहायक"
        ]
    },

    "Castor": {
        "scientific_name": "Ricinus communis",
        "why_medicinal": "Castor oil extracted from seeds is a well-known natural laxative and skin/hair conditioner.",
        "parts_used": "Seed oil, leaves",
        "uses": [
            "Natural laxative (castor oil)",
            "Moisturizes skin and promotes hair growth",
            "Leaves used externally for joint pain relief",
            "Anti-inflammatory applications"
        ],
        "precautions": "Raw seeds are highly toxic (contain ricin); only processed oil is safe for use.",
        "telugu_name": "ఆముదం చెట్టు",
        "hindi_name": "अरंडी",
        "uses_te": [
            "సహజ విరేచనకారి (ఆముదం నూనె)",
            "చర్మానికి తేమనిస్తుంది మరియు జుట్టు పెరుగుదలను ప్రోత్సహిస్తుంది",
            "కీళ్ల నొప్పుల ఉపశమనానికి ఆకులను బాహ్యంగా వాడతారు",
            "వాపు నివారణకు వాడతారు"
        ],
        "uses_hi": [
            "प्राकृतिक रेचक (अरंडी का तेल)",
            "त्वचा को नमी देता है और बालों की वृद्धि को बढ़ावा देता है",
            "जोड़ों के दर्द से राहत के लिए पत्तियों का बाहरी उपयोग",
            "सूजनरोधी उपयोग"
        ]
    },

    "Curry_Leaf": {
        "scientific_name": "Murraya koenigii",
        "why_medicinal": "Leaves are rich in antioxidants, iron and plant compounds that support digestion and hair health.",
        "parts_used": "Leaves",
        "uses": [
            "Aids digestion",
            "Helps control blood sugar levels",
            "Prevents premature graying and hair fall",
            "Rich source of antioxidants and iron"
        ],
        "precautions": "Generally safe as a food ingredient in normal culinary amounts.",
        "telugu_name": "కరివేపాకు",
        "hindi_name": "करी पत्ता (मीठा नीम)",
        "uses_te": [
            "జీర్ణక్రియకు సహాయపడుతుంది",
            "రక్తంలో చక్కెర స్థాయిలను నియంత్రించడంలో సహాయపడుతుంది",
            "అకాల తెల్ల జుట్టు మరియు జుట్టు రాలడాన్ని నివారిస్తుంది",
            "యాంటీఆక్సిడెంట్లు మరియు ఐరన్ యొక్క గొప్ప మూలం"
        ],
        "uses_hi": [
            "पाचन में सहायक",
            "रक्त शर्करा के स्तर को नियंत्रित करने में मदद करता है",
            "समय से पहले बाल सफेद होने और झड़ने से रोकता है",
            "एंटीऑक्सीडेंट्स और आयरन का समृद्ध स्रोत"
        ]
    },

    "Doddapatre": {
        "scientific_name": "Plectranthus amboinicus (Indian Borage)",
        "why_medicinal": "Leaves contain aromatic oils with strong expectorant and antimicrobial properties.",
        "parts_used": "Leaves",
        "uses": [
            "Relieves cough, cold and congestion",
            "Used for skin infections and insect bites",
            "Aids digestion",
            "Traditional remedy for sore throat"
        ],
        "precautions": "Generally safe in traditional doses; avoid excessive raw leaf consumption.",
        "telugu_name": "వాము ఆకు (దొడ్డపత్రె)",
        "hindi_name": "पत्थरचूर (डोड्डापत्रे)",
        "uses_te": [
            "దగ్గు, జలుబు మరియు ఛాతీ బిగుసుకుపోవడం నుండి ఉపశమనం",
            "చర్మ ఇన్ఫెక్షన్లు మరియు కీటకాల కాటుకు వాడతారు",
            "జీర్ణక్రియకు సహాయపడుతుంది",
            "గొంతు నొప్పికి సాంప్రదాయ చికిత్స"
        ],
        "uses_hi": [
            "खांसी, जुकाम और जमाव से राहत देता है",
            "त्वचा संक्रमण और कीड़े के काटने पर उपयोग",
            "पाचन में सहायक",
            "गले की खराश के लिए पारंपरिक उपचार"
        ]
    },

    "Ekka": {
        "scientific_name": "Calotropis gigantea",
        "why_medicinal": "Latex and other parts contain compounds used in very controlled traditional external preparations.",
        "parts_used": "Latex, leaves, root bark (external use only)",
        "uses": [
            "Traditionally applied externally for skin ailments",
            "Used in some traditional pain-relief preparations"
        ],
        "precautions": "Latex is toxic and can cause severe irritation; never for internal/uncontrolled use.",
        "telugu_name": "జిల్లేడు",
        "hindi_name": "आक (मदार)",
        "uses_te": [
            "చర్మ వ్యాధులకు బాహ్యంగా సాంప్రదాయకంగా వాడతారు",
            "కొన్ని సాంప్రదాయ నొప్పి నివారణ తయారీలలో వాడతారు"
        ],
        "uses_hi": [
            "त्वचा रोगों के लिए पारंपरिक रूप से बाहरी उपयोग",
            "कुछ पारंपरिक दर्द निवारक तैयारियों में उपयोग"
        ]
    },

    "Ganike": {
        "scientific_name": "Solanum trilobatum",
        "why_medicinal": "Traditionally used in South Indian medicine for its expectorant and anti-asthmatic properties.",
        "parts_used": "Leaves, fruit",
        "uses": [
            "Relieves cough and asthma symptoms",
            "Used in traditional respiratory tonics",
            "Anti-inflammatory properties"
        ],
        "precautions": "Best used under traditional practitioner guidance.",
        "telugu_name": "ములక (గనికే)",
        "hindi_name": "गनिके (कंटकारी प्रजाति)",
        "uses_te": [
            "దగ్గు మరియు ఆస్తమా లక్షణాల నుండి ఉపశమనం",
            "సాంప్రదాయ శ్వాసకోశ టానిక్‌లలో వాడతారు",
            "వాపు నివారణ గుణాలు"
        ],
        "uses_hi": [
            "खांसी और अस्थमा के लक्षणों से राहत देता है",
            "पारंपरिक श्वसन टॉनिक में उपयोग",
            "सूजनरोधी गुण"
        ]
    },

    "Gauva": {
        "scientific_name": "Psidium guajava (Guava)",
        "why_medicinal": "Leaves and fruit are rich in Vitamin C, fiber and antioxidants that support digestion and immunity.",
        "parts_used": "Leaves, fruit",
        "uses": [
            "Leaf tea helps with diarrhea",
            "Boosts immunity (high Vitamin C in fruit)",
            "Helps control blood sugar levels",
            "Used for oral health (leaf chewing)"
        ],
        "precautions": "Generally safe; excessive leaf extract may cause mild stomach upset.",
        "telugu_name": "జామ",
        "hindi_name": "अमरूद",
        "uses_te": [
            "ఆకుల టీ విరేచనాలకు సహాయపడుతుంది",
            "రోగనిరోధక శక్తిని పెంచుతుంది (పండులో అధిక విటమిన్ సి)",
            "రక్తంలో చక్కెర స్థాయిలను నియంత్రించడంలో సహాయపడుతుంది",
            "నోటి ఆరోగ్యానికి వాడతారు (ఆకులు నమలడం)"
        ],
        "uses_hi": [
            "पत्तियों की चाय दस्त में मदद करती है",
            "रोग प्रतिरोधक क्षमता बढ़ाता है (फल में विटामिन सी अधिक)",
            "रक्त शर्करा के स्तर को नियंत्रित करने में मदद करता है",
            "मौखिक स्वास्थ्य के लिए उपयोग (पत्ते चबाना)"
        ]
    },

    "Geranium": {
        "scientific_name": "Pelargonium graveolens",
        "why_medicinal": "Essential oil from its leaves has antimicrobial and skin-balancing properties.",
        "parts_used": "Leaves (essential oil)",
        "uses": [
            "Used in aromatherapy for stress relief",
            "Balances skin oil and treats acne",
            "Natural insect repellent",
            "Used for minor wound antisepsis"
        ],
        "precautions": "Essential oil should always be diluted before skin application.",
        "telugu_name": "జెరేనియం",
        "hindi_name": "जेरेनियम",
        "uses_te": [
            "ఒత్తిడి ఉపశమనానికి అరోమాథెరపీలో వాడతారు",
            "చర్మం నూనెను సమతుల్యం చేసి మొటిమలను నయం చేస్తుంది",
            "సహజ కీటక నివారిణి",
            "చిన్న గాయాల క్రిమిసంహారణకు వాడతారు"
        ],
        "uses_hi": [
            "तनाव से राहत के लिए अरोमाथेरेपी में उपयोग",
            "त्वचा के तेल को संतुलित करता है और मुहांसों का इलाज करता है",
            "प्राकृतिक कीट निवारक",
            "छोटे घावों के एंटीसेप्टिक उपचार के लिए उपयोग"
        ]
    },

    "Henna": {
        "scientific_name": "Lawsonia inermis",
        "why_medicinal": "Leaves contain lawsone, a natural dye with cooling and antimicrobial properties.",
        "parts_used": "Leaves",
        "uses": [
            "Natural hair and skin dye/conditioner",
            "Cooling effect used for headaches and fevers",
            "Antifungal and antibacterial applications",
            "Used to strengthen nails"
        ],
        "precautions": "Pure henna is safe; beware of chemically adulterated 'black henna' which can cause allergies.",
        "telugu_name": "గోరింట",
        "hindi_name": "मेहंदी",
        "uses_te": [
            "సహజ జుట్టు మరియు చర్మం రంగు/కండీషనర్",
            "తలనొప్పి మరియు జ్వరాలకు చల్లదనం ఇచ్చే గుణం వాడతారు",
            "ఫంగస్ మరియు బ్యాక్టీరియా నివారణ గుణాలు",
            "గోళ్లను బలపరచడానికి వాడతారు"
        ],
        "uses_hi": [
            "प्राकृतिक बाल और त्वचा रंगाई/कंडीशनर",
            "सिरदर्द और बुखार में ठंडक देने वाला प्रभाव",
            "फंगस और बैक्टीरिया रोधी उपयोग",
            "नाखूनों को मजबूत बनाने के लिए उपयोग"
        ]
    },

    "Hibiscus": {
        "scientific_name": "Hibiscus rosa-sinensis",
        "why_medicinal": "Flowers and leaves are rich in antioxidants and mucilage beneficial for hair and skin.",
        "parts_used": "Flowers, leaves",
        "uses": [
            "Promotes hair growth and reduces hair fall",
            "Used in herbal teas to help manage blood pressure",
            "Antioxidant skin care applications",
            "Traditionally used to regulate menstrual cycles"
        ],
        "precautions": "May lower blood pressure further in those already on BP medication.",
        "telugu_name": "మందారం",
        "hindi_name": "गुड़हल",
        "uses_te": [
            "జుట్టు పెరుగుదలను ప్రోత్సహిస్తుంది, జుట్టు రాలడాన్ని తగ్గిస్తుంది",
            "రక్తపోటును నియంత్రించడానికి హెర్బల్ టీలలో వాడతారు",
            "యాంటీఆక్సిడెంట్ చర్మ సంరక్షణలో వాడతారు",
            "ఋతుచక్రాన్ని క్రమబద్ధీకరించడానికి సాంప్రదాయకంగా వాడతారు"
        ],
        "uses_hi": [
            "बालों की वृद्धि को बढ़ावा देता है और बाल झड़ना कम करता है",
            "रक्तचाप को नियंत्रित करने में मदद के लिए हर्बल चाय में उपयोग",
            "एंटीऑक्सीडेंट त्वचा देखभाल में उपयोग",
            "मासिक धर्म चक्र को नियमित करने के लिए पारंपरिक रूप से उपयोग"
        ]
    },

    "Honge": {
        "scientific_name": "Pongamia pinnata (Indian Beech)",
        "why_medicinal": "Seed oil has antiseptic and anti-inflammatory compounds used in traditional skin treatments.",
        "parts_used": "Seed oil, leaves",
        "uses": [
            "Used for skin diseases and wound healing",
            "Anti-inflammatory applications (joint pain)",
            "Traditionally used against scabies and lice"
        ],
        "precautions": "For external use only; oil is not meant for internal consumption.",
        "telugu_name": "కానుగ",
        "hindi_name": "करंज",
        "uses_te": [
            "చర్మ వ్యాధులు మరియు గాయం మానడానికి వాడతారు",
            "వాపు నివారణకు వాడతారు (కీళ్ల నొప్పులు)",
            "గజ్జి మరియు పేలకు వ్యతిరేకంగా సాంప్రదాయకంగా వాడతారు"
        ],
        "uses_hi": [
            "त्वचा रोगों और घाव भरने के लिए उपयोग",
            "सूजनरोधी उपयोग (जोड़ों का दर्द)",
            "खाज और जूँ के खिलाफ पारंपरिक रूप से उपयोग"
        ]
    },

    "Insulin": {
        "scientific_name": "Costus igneus (Insulin Plant)",
        "why_medicinal": "Popularly called the 'insulin plant' because compounds in its leaves may help lower blood sugar.",
        "parts_used": "Leaves",
        "uses": [
            "Traditionally used to help manage Type 2 diabetes",
            "Antioxidant properties",
            "Supports overall metabolic health"
        ],
        "precautions": "Not a replacement for prescribed diabetes medication; consult a doctor before use.",
        "telugu_name": "ఇన్సులిన్ మొక్క",
        "hindi_name": "इन्सुलिन प्लांट (कोस्टस)",
        "uses_te": [
            "టైప్ 2 మధుమేహాన్ని నియంత్రించడంలో సాంప్రదాయకంగా వాడతారు",
            "యాంటీఆక్సిడెంట్ గుణాలు",
            "మొత్తం జీవక్రియ ఆరోగ్యానికి తోడ్పడుతుంది"
        ],
        "uses_hi": [
            "टाइप 2 मधुमेह को नियंत्रित करने में पारंपरिक रूप से मदद करता है",
            "एंटीऑक्सीडेंट गुण",
            "समग्र चयापचय स्वास्थ्य में सहायक"
        ]
    },

    "Jasmine": {
        "scientific_name": "Jasminum officinale",
        "why_medicinal": "Flowers contain aromatic compounds with calming and antiseptic effects.",
        "parts_used": "Flowers, leaves",
        "uses": [
            "Used in aromatherapy to reduce stress and improve mood",
            "Leaf paste used for skin ulcers",
            "Traditionally used for headaches",
            "Antiseptic mouth rinse from leaf decoction"
        ],
        "precautions": "Generally safe; essential oil should be diluted before skin use.",
        "telugu_name": "మల్లె",
        "hindi_name": "चमेली",
        "uses_te": [
            "ఒత్తిడిని తగ్గించి మానసిక స్థితిని మెరుగుపరచడానికి అరోమాథెరపీలో వాడతారు",
            "చర్మ పుండ్లకు ఆకుల పేస్ట్ వాడతారు",
            "తలనొప్పికి సాంప్రదాయకంగా వాడతారు",
            "ఆకుల కషాయంతో నోటి క్రిమిసంహారక కడుగుడు"
        ],
        "uses_hi": [
            "तनाव कम करने और मूड सुधारने के लिए अरोमाथेरेपी में उपयोग",
            "त्वचा के छालों के लिए पत्तियों का लेप",
            "सिरदर्द के लिए पारंपरिक रूप से उपयोग",
            "पत्तियों के काढ़े से मुंह की एंटीसेप्टिक कुल्ला"
        ]
    },

    "Lemon": {
        "scientific_name": "Citrus limon",
        "why_medicinal": "Rich in Vitamin C and citric acid, supporting immunity and digestion.",
        "parts_used": "Fruit, peel",
        "uses": [
            "Boosts immunity",
            "Aids digestion when taken with warm water",
            "Natural skin brightening agent",
            "Used in home remedies for sore throat"
        ],
        "precautions": "High acidity may erode tooth enamel or irritate sensitive stomachs if overused.",
        "telugu_name": "నిమ్మ",
        "hindi_name": "नींबू",
        "uses_te": [
            "రోగనిరోధక శక్తిని పెంచుతుంది",
            "గోరువెచ్చని నీటితో తీసుకుంటే జీర్ణక్రియకు సహాయపడుతుంది",
            "సహజ చర్మ ప్రకాశనకారి",
            "గొంతు నొప్పికి ఇంటి చిట్కాలలో వాడతారు"
        ],
        "uses_hi": [
            "रोग प्रतिरोधक क्षमता बढ़ाता है",
            "गुनगुने पानी के साथ लेने पर पाचन में मदद करता है",
            "प्राकृतिक त्वचा उज्ज्वलक",
            "गले की खराश के घरेलू उपचार में उपयोग"
        ]
    },

    "Lemon_grass": {
        "scientific_name": "Cymbopogon citratus",
        "why_medicinal": "Contains citral and other essential oils with anti-inflammatory and calming properties.",
        "parts_used": "Leaves, stalk",
        "uses": [
            "Relieves stress and promotes relaxation (tea)",
            "Aids digestion",
            "Natural mosquito repellent",
            "Helps reduce fever"
        ],
        "precautions": "Generally safe as tea; avoid excessive amounts during pregnancy.",
        "telugu_name": "నిమ్మగడ్డి",
        "hindi_name": "लेमन ग्रास (नींबू घास)",
        "uses_te": [
            "ఒత్తిడిని తగ్గించి ప్రశాంతతను ప్రోత్సహిస్తుంది (టీ)",
            "జీర్ణక్రియకు సహాయపడుతుంది",
            "సహజ దోమల నివారిణి",
            "జ్వరాన్ని తగ్గించడంలో సహాయపడుతుంది"
        ],
        "uses_hi": [
            "तनाव कम करता है और आराम को बढ़ावा देता है (चाय)",
            "पाचन में सहायक",
            "प्राकृतिक मच्छर निवारक",
            "बुखार कम करने में मदद करता है"
        ]
    },

    "Mango": {
        "scientific_name": "Mangifera indica",
        "why_medicinal": "Leaves and fruit contain antioxidants and compounds traditionally used for digestion and blood sugar support.",
        "parts_used": "Leaves, fruit",
        "uses": [
            "Leaf extract traditionally used to help manage blood sugar",
            "Fruit is rich in Vitamin A and C, boosting immunity",
            "Leaf decoction used for respiratory issues",
            "Supports digestive health"
        ],
        "precautions": "Generally safe; leaf extracts should be used in moderation.",
        "telugu_name": "మామిడి",
        "hindi_name": "आम",
        "uses_te": [
            "రక్తంలో చక్కెరను నియంత్రించడంలో సహాయపడటానికి ఆకుల సారాన్ని సాంప్రదాయకంగా వాడతారు",
            "పండులో విటమిన్ A మరియు C అధికంగా ఉండి రోగనిరోధక శక్తిని పెంచుతుంది",
            "శ్వాసకోశ సమస్యలకు ఆకుల కషాయం వాడతారు",
            "జీర్ణ ఆరోగ్యానికి తోడ్పడుతుంది"
        ],
        "uses_hi": [
            "रक्त शर्करा को नियंत्रित करने में मदद के लिए पत्तियों के अर्क का पारंपरिक उपयोग",
            "फल विटामिन ए और सी से भरपूर, प्रतिरोधक क्षमता बढ़ाता है",
            "श्वसन संबंधी समस्याओं के लिए पत्तियों का काढ़ा",
            "पाचन स्वास्थ्य में सहायक"
        ]
    },

    "Mint": {
        "scientific_name": "Mentha spp.",
        "why_medicinal": "Leaves contain menthol, which has cooling, digestive and decongestant properties.",
        "parts_used": "Leaves",
        "uses": [
            "Relieves indigestion and nausea",
            "Clears nasal congestion",
            "Freshens breath and supports oral health",
            "Cooling effect for headaches"
        ],
        "precautions": "May worsen acid reflux in some individuals.",
        "telugu_name": "పుదీనా",
        "hindi_name": "पुदीना",
        "uses_te": [
            "అజీర్ణం మరియు వికారం నుండి ఉపశమనం",
            "ముక్కు దిబ్బడను తొలగిస్తుంది",
            "శ్వాసను తాజాగా ఉంచి నోటి ఆరోగ్యానికి తోడ్పడుతుంది",
            "తలనొప్పికి చల్లదనం ఇచ్చే గుణం"
        ],
        "uses_hi": [
            "अपच और मतली से राहत देता है",
            "नाक की जमाव को साफ करता है",
            "सांसों को ताज़ा करता है और मौखिक स्वास्थ्य में सहायक",
            "सिरदर्द के लिए ठंडक देने वाला प्रभाव"
        ]
    },

    "Nagadali": {
        "scientific_name": "Clitoria ternatea (related regional plant)",
        "why_medicinal": "Traditionally used for its calming and antioxidant properties in regional folk medicine.",
        "parts_used": "Leaves, flowers",
        "uses": [
            "Used in traditional teas for relaxation",
            "Antioxidant properties",
            "Traditionally used for mild fevers"
        ],
        "precautions": "Consult a local herbal practitioner for correct traditional usage.",
        "telugu_name": "నాగదాలి",
        "hindi_name": "नागदली",
        "uses_te": [
            "ప్రశాంతత కోసం సాంప్రదాయ టీలలో వాడతారు",
            "యాంటీఆక్సిడెంట్ గుణాలు",
            "తేలికపాటి జ్వరాలకు సాంప్రదాయకంగా వాడతారు"
        ],
        "uses_hi": [
            "आराम के लिए पारंपरिक चाय में उपयोग",
            "एंटीऑक्सीडेंट गुण",
            "हल्के बुखार के लिए पारंपरिक रूप से उपयोग"
        ]
    },

    "Neem": {
        "scientific_name": "Azadirachta indica",
        "why_medicinal": "One of the most powerful natural antibacterial, antifungal and antiviral plants used across Ayurveda.",
        "parts_used": "Leaves, bark, seed oil",
        "uses": [
            "Treats skin conditions like acne and eczema",
            "Natural antibacterial and antifungal agent",
            "Used in oral care (neem twigs, toothpaste)",
            "Blood purifier in traditional medicine"
        ],
        "precautions": "Avoid oral use during pregnancy; excessive intake may affect fertility.",
        "telugu_name": "వేప",
        "hindi_name": "नीम",
        "uses_te": [
            "మొటిమలు మరియు ఎగ్జిమా వంటి చర్మ సమస్యలను నయం చేస్తుంది",
            "సహజ యాంటీ బాక్టీరియల్ మరియు యాంటీ ఫంగల్ ఏజెంట్",
            "నోటి సంరక్షణలో వాడతారు (వేప పుల్లలు, టూత్‌పేస్ట్)",
            "సాంప్రదాయ వైద్యంలో రక్త శుద్ధికారిగా వాడతారు"
        ],
        "uses_hi": [
            "मुंहासों और एक्जिमा जैसी त्वचा समस्याओं का इलाज करता है",
            "प्राकृतिक जीवाणुरोधी और फफूंदरोधी एजेंट",
            "मौखिक देखभाल में उपयोग (नीम की दातुन, टूथपेस्ट)",
            "पारंपरिक चिकित्सा में रक्त शोधक"
        ]
    },

    "Nithyapushpa": {
        "scientific_name": "Catharanthus roseus (Vinca/Periwinkle)",
        "why_medicinal": "Contains powerful alkaloids (vincristine, vinblastine) that are the basis for important cancer medications.",
        "parts_used": "Leaves (used only in pharmaceutical extraction)",
        "uses": [
            "Source of alkaloids used in modern chemotherapy drugs",
            "Traditionally used for diabetes management (leaf extract)"
        ],
        "precautions": "HIGHLY TOXIC in raw form; never self-medicate — used only in controlled pharmaceutical settings.",
        "telugu_name": "నిత్యపుష్పం (సదాబహార్)",
        "hindi_name": "सदाबहार",
        "uses_te": [
            "ఆధునిక కీమోథెరపీ మందులలో వాడే ఆల్కలాయిడ్ల మూలం",
            "మధుమేహ నిర్వహణకు సాంప్రదాయకంగా వాడతారు (ఆకుల సారం)"
        ],
        "uses_hi": [
            "आधुनिक कीमोथेरेपी दवाओं में प्रयुक्त एल्कलॉइड का स्रोत",
            "मधुमेह प्रबंधन के लिए पारंपरिक रूप से उपयोग (पत्तियों का अर्क)"
        ]
    },

    "Nooni": {
        "scientific_name": "Morinda citrifolia (Noni)",
        "why_medicinal": "Fruit contains antioxidants and compounds traditionally believed to boost immunity and reduce inflammation.",
        "parts_used": "Fruit, leaves",
        "uses": [
            "Traditionally used to boost immunity",
            "Anti-inflammatory applications for joint pain",
            "Used for digestive health",
            "Leaves used externally for wound healing"
        ],
        "precautions": "Strong smell/taste; excessive consumption may affect liver in rare cases — use in moderation.",
        "telugu_name": "నూని",
        "hindi_name": "नोनी",
        "uses_te": [
            "రోగనిరోధక శక్తిని పెంచడానికి సాంప్రదాయకంగా వాడతారు",
            "కీళ్ల నొప్పులకు వాపు నివారణ వాడకం",
            "జీర్ణ ఆరోగ్యానికి వాడతారు",
            "గాయం మానడానికి ఆకులను బాహ్యంగా వాడతారు"
        ],
        "uses_hi": [
            "प्रतिरोधक क्षमता बढ़ाने के लिए पारंपरिक रूप से उपयोग",
            "जोड़ों के दर्द के लिए सूजनरोधी उपयोग",
            "पाचन स्वास्थ्य के लिए उपयोग",
            "घाव भरने के लिए पत्तियों का बाहरी उपयोग"
        ]
    },

    "Pappaya": {
        "scientific_name": "Carica papaya",
        "why_medicinal": "Contains the enzyme papain, which aids digestion, along with leaves used for platelet support.",
        "parts_used": "Fruit, leaves, seeds",
        "uses": [
            "Fruit aids digestion (papain enzyme)",
            "Leaf extract traditionally used to help raise platelet count (e.g., in dengue recovery)",
            "Seeds traditionally used for deworming",
            "Rich source of Vitamin A and C"
        ],
        "precautions": "Unripe papaya and leaf extract should be avoided during pregnancy.",
        "telugu_name": "బొప్పాయి",
        "hindi_name": "पपीता",
        "uses_te": [
            "పండు జీర్ణక్రియకు సహాయపడుతుంది (పపైన్ ఎంజైమ్)",
            "ప్లేట్‌లెట్ కౌంట్ పెంచడానికి ఆకుల సారాన్ని సాంప్రదాయకంగా వాడతారు (డెంగ్యూ కోలుకోవడంలో)",
            "నట్టల నివారణకు విత్తనాలను సాంప్రదాయకంగా వాడతారు",
            "విటమిన్ A మరియు C యొక్క గొప్ప మూలం"
        ],
        "uses_hi": [
            "फल पाचन में मदद करता है (पपेन एंजाइम)",
            "प्लेटलेट काउंट बढ़ाने में मदद के लिए पत्तियों के अर्क का पारंपरिक उपयोग (जैसे डेंगू से रिकवरी में)",
            "कृमिनाशक के लिए बीजों का पारंपरिक उपयोग",
            "विटामिन ए और सी का समृद्ध स्रोत"
        ]
    },

    "Pepper": {
        "scientific_name": "Piper nigrum (Black Pepper)",
        "why_medicinal": "Contains piperine, which enhances nutrient absorption and has digestive, anti-inflammatory properties.",
        "parts_used": "Fruit (peppercorns)",
        "uses": [
            "Aids digestion and relieves bloating",
            "Enhances absorption of other nutrients/medicines (piperine)",
            "Used in home remedies for cough and cold",
            "Anti-inflammatory properties"
        ],
        "precautions": "Excessive intake may irritate the stomach lining.",
        "telugu_name": "మిరియాలు",
        "hindi_name": "काली मिर्च",
        "uses_te": [
            "జీర్ణక్రియకు సహాయపడుతుంది మరియు ఉబ్బరాన్ని తగ్గిస్తుంది",
            "ఇతర పోషకాలు/మందుల శోషణను పెంచుతుంది (పైపరిన్)",
            "దగ్గు మరియు జలుబుకు ఇంటి చిట్కాలలో వాడతారు",
            "వాపు నివారణ గుణాలు"
        ],
        "uses_hi": [
            "पाचन में सहायक और सूजन कम करता है",
            "अन्य पोषक तत्वों/दवाओं के अवशोषण को बढ़ाता है (पिपेरिन)",
            "खांसी और जुकाम के घरेलू उपचार में उपयोग",
            "सूजनरोधी गुण"
        ]
    },

    "Pomegranate": {
        "scientific_name": "Punica granatum",
        "why_medicinal": "Rich in polyphenol antioxidants that support heart health and reduce inflammation.",
        "parts_used": "Fruit, peel, leaves",
        "uses": [
            "Supports heart health and healthy blood pressure",
            "Rich source of antioxidants",
            "Peel decoction used traditionally for diarrhea",
            "Helps in wound healing"
        ],
        "precautions": "Generally safe; peel extracts should be used in moderation.",
        "telugu_name": "దానిమ్మ",
        "hindi_name": "अनार",
        "uses_te": [
            "గుండె ఆరోగ్యం మరియు ఆరోగ్యకరమైన రక్తపోటుకు తోడ్పడుతుంది",
            "యాంటీఆక్సిడెంట్ల గొప్ప మూలం",
            "విరేచనాలకు తొక్క కషాయాన్ని సాంప్రదాయకంగా వాడతారు",
            "గాయం మానడంలో సహాయపడుతుంది"
        ],
        "uses_hi": [
            "हृदय स्वास्थ्य और स्वस्थ रक्तचाप में सहायक",
            "एंटीऑक्सीडेंट्स का समृद्ध स्रोत",
            "दस्त के लिए छिलके के काढ़े का पारंपरिक उपयोग",
            "घाव भरने में मदद करता है"
        ]
    },

    "Raktachandini": {
        "scientific_name": "Pterocarpus santalinus (Red Sandalwood, related species)",
        "why_medicinal": "Contains natural pigments and compounds traditionally used for their cooling and skin-healing properties.",
        "parts_used": "Wood/bark, leaves",
        "uses": [
            "Used in traditional skin care for pigmentation and blemishes",
            "Cooling paste used for skin inflammation",
            "Traditionally used in Ayurvedic formulations for wound healing"
        ],
        "precautions": "For external/traditional use as advised by a practitioner; not for casual internal use.",
        "telugu_name": "రక్తచందనం",
        "hindi_name": "रक्तचंदन",
        "uses_te": [
            "చర్మం మీద మచ్చలు మరియు రంగు మార్పులకు సాంప్రదాయ చర్మ సంరక్షణలో వాడతారు",
            "చర్మం వాపుకు చల్లదనం ఇచ్చే పేస్ట్ వాడతారు",
            "గాయం మానడానికి ఆయుర్వేద తయారీలలో సాంప్రదాయకంగా వాడతారు"
        ],
        "uses_hi": [
            "त्वचा के दाग-धब्बों के लिए पारंपरिक त्वचा देखभाल में उपयोग",
            "त्वचा की सूजन के लिए ठंडक देने वाला लेप",
            "घाव भरने के लिए आयुर्वेदिक फॉर्मूलेशन में पारंपरिक उपयोग"
        ]
    },

    "Rose": {
        "scientific_name": "Rosa spp.",
        "why_medicinal": "Petals contain antioxidants and rose water has long been used for its calming, skin-soothing properties.",
        "parts_used": "Petals, buds",
        "uses": [
            "Rose water soothes and tones skin",
            "Used in aromatherapy to reduce stress",
            "Mild laxative effect (rose petal preparations)",
            "Anti-inflammatory skin applications"
        ],
        "precautions": "Generally very safe; patch-test rose products for allergies.",
        "telugu_name": "గులాబీ",
        "hindi_name": "गुलाब",
        "uses_te": [
            "గులాబీ నీరు చర్మాన్ని ఉపశమింపజేసి టోన్ చేస్తుంది",
            "ఒత్తిడిని తగ్గించడానికి అరోమాథెరపీలో వాడతారు",
            "తేలికపాటి విరేచనకారి ప్రభావం (గులాబీ రేకుల తయారీలు)",
            "వాపు నివారణ చర్మ వాడకాలు"
        ],
        "uses_hi": [
            "गुलाब जल त्वचा को शांत करता है और निखारता है",
            "तनाव कम करने के लिए अरोमाथेरेपी में उपयोग",
            "हल्का रेचक प्रभाव (गुलाब की पंखुड़ियों की तैयारी)",
            "सूजनरोधी त्वचा उपयोग"
        ]
    },

    "Sapota": {
        "scientific_name": "Manilkara zapota (Chikoo)",
        "why_medicinal": "Fruit and bark are rich in tannins and nutrients traditionally used for digestive and energy support.",
        "parts_used": "Fruit, bark, leaves",
        "uses": [
            "Fruit is energy-rich and aids digestion",
            "Bark decoction traditionally used for fever and diarrhea",
            "Rich source of dietary fiber",
            "Leaves used in traditional remedies for cough"
        ],
        "precautions": "Generally safe as a food fruit; use bark preparations only in traditional doses.",
        "telugu_name": "సపోటా",
        "hindi_name": "चीकू",
        "uses_te": [
            "పండు శక్తినిచ్చేదిగా ఉండి జీర్ణక్రియకు సహాయపడుతుంది",
            "జ్వరం మరియు విరేచనాలకు బెరడు కషాయాన్ని సాంప్రదాయకంగా వాడతారు",
            "ఆహార ఫైబర్ యొక్క గొప్ప మూలం",
            "దగ్గుకు సాంప్రదాయ చికిత్సలలో ఆకులను వాడతారు"
        ],
        "uses_hi": [
            "फल ऊर्जा से भरपूर होता है और पाचन में सहायक है",
            "बुखार और दस्त के लिए छाल के काढ़े का पारंपरिक उपयोग",
            "आहार फाइबर का समृद्ध स्रोत",
            "खांसी के पारंपरिक उपचार में पत्तियों का उपयोग"
        ]
    },

    "Tulasi": {
        "scientific_name": "Ocimum tenuiflorum (Holy Basil)",
        "why_medicinal": "One of the most sacred and widely used Ayurvedic herbs, rich in essential oils with antimicrobial and adaptogenic properties.",
        "parts_used": "Leaves",
        "uses": [
            "Relieves cough, cold and respiratory issues",
            "Boosts immunity",
            "Reduces stress (adaptogenic properties)",
            "Used as a natural antiseptic for minor ailments"
        ],
        "precautions": "Generally very safe; may have mild blood-thinning effect in very large doses.",
        "telugu_name": "తులసి",
        "hindi_name": "तुलसी",
        "uses_te": [
            "దగ్గు, జలుబు మరియు శ్వాసకోశ సమస్యల నుండి ఉపశమనం",
            "రోగనిరోధక శక్తిని పెంచుతుంది",
            "ఒత్తిడిని తగ్గిస్తుంది (అడాప్టోజెనిక్ గుణాలు)",
            "చిన్న అనారోగ్యాలకు సహజ క్రిమిసంహారకంగా వాడతారు"
        ],
        "uses_hi": [
            "खांसी, जुकाम और श्वसन संबंधी समस्याओं से राहत देता है",
            "रोग प्रतिरोधक क्षमता बढ़ाता है",
            "तनाव कम करता है (एडाप्टोजेनिक गुण)",
            "छोटी बीमारियों के लिए प्राकृतिक एंटीसेप्टिक के रूप में उपयोग"
        ]
    },

    "Wood_sorel": {
        "scientific_name": "Oxalis corniculata (Wood Sorrel)",
        "why_medicinal": "Leaves contain oxalic acid and vitamin C, traditionally used for digestive and cooling remedies.",
        "parts_used": "Leaves",
        "uses": [
            "Traditionally used to relieve indigestion",
            "Cooling effect used for fevers",
            "Used in traditional remedies for mouth ulcers",
            "Antioxidant properties"
        ],
        "precautions": "Contains oxalic acid — avoid excessive consumption, especially for those with kidney stones.",
        "telugu_name": "పులిచింత ఆకు",
        "hindi_name": "खट्टी बूटी (अम्रुल)",
        "uses_te": [
            "అజీర్ణం నుండి ఉపశమనం కోసం సాంప్రదాయకంగా వాడతారు",
            "జ్వరాలకు చల్లదనం ఇచ్చే గుణం వాడతారు",
            "నోటి పుండ్లకు సాంప్రదాయ చికిత్సలలో వాడతారు",
            "యాంటీఆక్సిడెంట్ గుణాలు"
        ],
        "uses_hi": [
            "अपच से राहत के लिए पारंपरिक रूप से उपयोग",
            "बुखार के लिए ठंडक देने वाला प्रभाव",
            "मुंह के छालों के पारंपरिक उपचार में उपयोग",
            "एंटीऑक्सीडेंट गुण"
        ]
    },
}


def get_plant_info(plant_name: str, lang: str = "en"):
    """
    Return the medicinal info dictionary for a given plant name.
    Falls back to a generic 'not available' entry if the plant
    is not found in the database (keeps the API safe from KeyErrors).

    Parameters
    ----------
    plant_name : str
        The predicted class name (e.g. "Tulasi").
    lang : str
        Display language for the name + uses list.
        One of "en" (English, default), "te" (Telugu), "hi" (Hindi).
        Unknown values silently fall back to "en".

    The returned dict always contains the original English fields
    (scientific_name, why_medicinal, parts_used, uses, precautions)
    PLUS two convenience keys for the UI:
        - "display_name" : the plant name in the requested language
        - "localized_uses": the uses list in the requested language
    """
    info = PLANT_INFO.get(plant_name)

    if info is None:
        fallback = {
            "scientific_name": "Not available",
            "why_medicinal": "Detailed medicinal information for this plant is not yet available in our database.",
            "parts_used": "Not available",
            "uses": [],
            "precautions": "Please consult a certified herbal/medical practitioner before use.",
            "telugu_name": plant_name,
            "hindi_name": plant_name,
            "uses_te": [],
            "uses_hi": [],
        }
        info = fallback

    result = dict(info)  # shallow copy so callers can't mutate the DB

    if lang == "te":
        result["display_name"] = info.get("telugu_name", plant_name)
        result["localized_uses"] = info.get("uses_te") or info.get("uses", [])
    elif lang == "hi":
        result["display_name"] = info.get("hindi_name", plant_name)
        result["localized_uses"] = info.get("uses_hi") or info.get("uses", [])
    else:
        result["display_name"] = plant_name
        result["localized_uses"] = info.get("uses", [])

    return result