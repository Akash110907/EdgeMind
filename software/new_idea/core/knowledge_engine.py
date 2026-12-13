
import re
from difflib import SequenceMatcher


# ============================================================
# 1. TEXT NORMALIZATION
# ============================================================

def normalize_text(text):

    text = str(text).lower().strip()

    text = text.replace("’", "'")
    text = text.replace("'", "")

    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


STOP_WORDS = {
    "what", "is", "are", "was", "were", "the", "a", "an",
    "of", "in", "on", "to", "for", "and", "or", "with",
    "how", "does", "do", "can", "could", "would", "explain",
    "define", "tell", "me", "about", "please", "describe",
    "give", "show", "it", "its", "this", "that", "work",
    "works", "working", "used", "use", "uses"
}


def extract_terms(text):

    return [
        word for word in normalize_text(text).split()
        if word not in STOP_WORDS
    ]


# ============================================================
# 2. KNOWLEDGE RECORD CREATOR
# ============================================================

def topic(
    definition,
    aliases=(),
    category="General",
    working=None,
    formula=None,
    applications=None,
    advantages=None,
    disadvantages=None,
    related=()
):

    return {
        "definition": definition,
        "aliases": list(aliases),
        "category": category,
        "working": working,
        "formula": formula,
        "applications": applications,
        "advantages": advantages,
        "disadvantages": disadvantages,
        "related": list(related)
    }


# ============================================================
# 3. STRUCTURED KNOWLEDGE DATABASE
# ============================================================

KNOWLEDGE = {

    # --------------------------------------------------------
    # ELECTRICAL ENGINEERING
    # --------------------------------------------------------

    "voltage": topic(
        "Voltage is the electrical potential difference "
        "between two points. Its SI unit is Volt (V).",
        aliases=["potential difference"],
        category="Electrical Engineering",
        formula="V = W / Q",
        related=["current", "resistance", "ohms law"]
    ),

    "current": topic(
        "Electric current is the rate of flow of electric charge. "
        "Its SI unit is Ampere (A).",
        category="Electrical Engineering",
        formula="I = Q / t",
        related=["voltage", "resistance", "ohms law"]
    ),

    "resistance": topic(
        "Resistance is the opposition offered to the flow of "
        "electric current. Its SI unit is Ohm (Ω).",
        category="Electrical Engineering",
        formula="R = V / I",
        related=["voltage", "current", "ohms law"]
    ),

    "ohms law": topic(
        "Ohm's Law states that voltage equals current multiplied "
        "by resistance, provided physical conditions remain constant.",
        aliases=["ohm law"],
        category="Electrical Engineering",
        formula="V = I × R",
        related=["voltage", "current", "resistance"]
    ),

    "electromagnetic induction": topic(
        "Electromagnetic induction is the process of producing "
        "an electromotive force (EMF) when magnetic flux linking "
        "a conductor or coil changes.",
        category="Electrical Engineering",
        formula="e = -N(dΦ/dt)",
        related=["generator", "transformer", "inductor"]
    ),

    "electrical power": topic(
        "Electrical power is the rate at which electrical energy "
        "is transferred. Its unit is Watt (W).",
        aliases=["power"],
        category="Electrical Engineering",
        formula="P = V × I",
        related=["voltage", "current", "electrical energy"]
    ),

    "electrical energy": topic(
        "Electrical energy is the energy transferred by electric "
        "current. It is commonly measured in Joules (J) or kWh.",
        category="Electrical Engineering",
        formula="E = P × t",
        related=["electrical power", "current", "voltage"]
    ),

    "transformer": topic(
        "A transformer transfers AC electrical energy between "
        "circuits through electromagnetic induction. It can "
        "increase or decrease AC voltage.",
        category="Electrical Engineering",
        working="Alternating current in the primary winding creates "
        "a changing magnetic flux in the core. This flux induces "
        "voltage in the secondary winding.",
        formula="Vs / Vp = Ns / Np",
        applications=["Power transmission", "Voltage conversion"],
        related=["electromagnetic induction", "alternating current"]
    ),

    "electric motor": topic(
        "An electric motor converts electrical energy into "
        "mechanical energy.",
        aliases=["motor"],
        category="Electrical Engineering",
        applications=["Electric vehicles", "Pumps", "Fans", "Industrial machines"],
        related=["generator", "electromagnetic induction"]
    ),

    "generator": topic(
        "An electrical generator converts mechanical energy "
        "into electrical energy through electromagnetic induction.",
        category="Electrical Engineering",
        related=["electric motor", "electromagnetic induction"]
    ),

    "alternating current": topic(
        "Alternating Current (AC) is electric current that "
        "periodically changes its magnitude and direction.",
        aliases=["ac"],
        category="Electrical Engineering",
        related=["direct current", "frequency", "transformer"]
    ),

    "direct current": topic(
        "Direct Current (DC) flows in one direction.",
        aliases=["dc"],
        category="Electrical Engineering",
        related=["alternating current", "rectifier"]
    ),

    "frequency": topic(
        "Frequency is the number of cycles of a periodic signal "
        "per second. Its SI unit is Hertz (Hz).",
        category="Electrical Engineering",
        formula="f = 1 / T",
        related=["alternating current"]
    ),

    "kirchhoff current law": topic(
        "Kirchhoff's Current Law (KCL) states that the total "
        "current entering a junction equals the total current "
        "leaving that junction.",
        aliases=["kcl", "kirchhoffs current law"],
        category="Electrical Engineering",
        formula="ΣI = 0",
        related=["current", "kirchhoff voltage law"]
    ),

    "kirchhoff voltage law": topic(
        "Kirchhoff's Voltage Law (KVL) states that the algebraic "
        "sum of all voltages around a closed electrical loop is zero.",
        aliases=["kvl", "kirchhoffs voltage law"],
        category="Electrical Engineering",
        formula="ΣV = 0",
        related=["voltage", "kirchhoff current law"]
    ),

    "inductance": topic(
        "Inductance is the property of a circuit that opposes "
        "changes in electric current. Its unit is Henry (H).",
        category="Electrical Engineering",
        related=["inductor", "electromagnetic induction"]
    ),

    "capacitance": topic(
        "Capacitance is the ability of a component to store "
        "electric charge per unit voltage. Its unit is Farad (F).",
        category="Electrical Engineering",
        formula="C = Q / V",
        related=["capacitor", "voltage"]
    ),

    "impedance": topic(
        "Impedance is the total opposition an AC circuit offers "
        "to current. It includes resistance and reactance and "
        "is measured in Ohms (Ω).",
        category="Electrical Engineering",
        related=["resistance", "alternating current"]
    ),

    "power factor": topic(
        "Power factor is the ratio of real power to apparent "
        "power in an AC circuit.",
        category="Electrical Engineering",
        formula="Power factor = P / S",
        related=["electrical power", "alternating current"]
    ),

    # --------------------------------------------------------
    # ELECTRONICS
    # --------------------------------------------------------

    "semiconductor": topic(
        "A semiconductor is a material whose electrical conductivity "
        "lies between that of a conductor and an insulator.",
        category="Electronics",
        related=["diode", "transistor", "integrated circuit"]
    ),

    "diode": topic(
        "A diode is a semiconductor device that primarily allows "
        "current to flow in one direction.",
        category="Electronics",
        related=["semiconductor", "led", "rectifier"]
    ),

    "zener diode": topic(
        "A Zener diode is designed to operate in reverse breakdown "
        "and is commonly used for voltage regulation.",
        category="Electronics",
        related=["diode", "voltage"]
    ),

    "led": topic(
        "A Light Emitting Diode (LED) is a semiconductor device "
        "that emits light when forward current flows through it.",
        aliases=["light emitting diode"],
        category="Electronics",
        related=["diode", "semiconductor"]
    ),

    "transistor": topic(
        "A transistor is a semiconductor device commonly used "
        "for electronic switching and signal amplification.",
        category="Electronics",
        related=["semiconductor", "mosfet"]
    ),

    "mosfet": topic(
        "A MOSFET is a voltage-controlled semiconductor transistor "
        "widely used for switching and amplification.",
        aliases=[
            "metal oxide semiconductor field effect transistor"
        ],
        category="Electronics",
        related=["transistor", "pwm"]
    ),

    "capacitor": topic(
        "A capacitor stores electrical energy in an electric field. "
        "Its capacitance is measured in Farads (F).",
        category="Electronics",
        formula="Q = C × V",
        related=["capacitance", "inductor", "resistor"]
    ),

    "inductor": topic(
        "An inductor stores energy in a magnetic field when current "
        "flows through it. Its unit is Henry (H).",
        category="Electronics",
        related=["inductance", "capacitor"]
    ),

    "resistor": topic(
        "A resistor is an electronic component that limits or "
        "controls electric current.",
        category="Electronics",
        formula="V = I × R",
        related=["resistance", "capacitor"]
    ),

    "integrated circuit": topic(
        "An Integrated Circuit (IC) is a compact electronic circuit "
        "fabricated on a semiconductor chip.",
        aliases=["ic", "chip"],
        category="Electronics",
        related=["microprocessor", "microcontroller"]
    ),

    "microcontroller": topic(
        "A microcontroller is an integrated circuit containing "
        "a processor, memory and input/output peripherals, "
        "designed for embedded control applications.",
        aliases=["micro controller"],
        category="Electronics",
        applications=["Embedded systems", "IoT", "Robotics"],
        related=["microprocessor", "esp32", "arduino"]
    ),

    "microprocessor": topic(
        "A microprocessor is a programmable processing unit that "
        "executes instructions. It typically uses external memory "
        "and peripherals to form a complete system.",
        aliases=["micro processor"],
        category="Electronics",
        related=["microcontroller", "integrated circuit"]
    ),

    "operational amplifier": topic(
        "An operational amplifier (op-amp) is a high-gain "
        "electronic amplifier used in analog circuits.",
        aliases=["op amp", "opamp"],
        category="Electronics",
        related=["transistor", "analog electronics"]
    ),

    "pwm": topic(
        "Pulse Width Modulation (PWM) controls average output "
        "power by varying the duty cycle of a digital pulse signal.",
        aliases=["pulse width modulation"],
        category="Electronics",
        applications=["Motor speed control", "LED dimming", "Power conversion"],
        related=["mosfet", "microcontroller"]
    ),

    "adc": topic(
        "An Analog-to-Digital Converter (ADC) converts an analog "
        "signal into digital numerical values.",
        aliases=[
            "analog to digital converter",
            "analogue to digital converter"
        ],
        category="Electronics",
        related=["dac", "sensor", "microcontroller"]
    ),

    "dac": topic(
        "A Digital-to-Analog Converter (DAC) converts digital "
        "data into a corresponding analog voltage or current.",
        aliases=[
            "digital to analog converter",
            "digital to analogue converter"
        ],
        category="Electronics",
        related=["adc", "microcontroller"]
    ),

    "sensor": topic(
        "A sensor detects a physical quantity such as temperature, "
        "light, pressure or motion and produces a corresponding signal.",
        aliases=["sensors"],
        category="Electronics",
        applications=["Robotics", "IoT", "Industrial monitoring"],
        related=["adc", "actuator"]
    ),

    "actuator": topic(
        "An actuator converts a control signal into physical action, "
        "such as movement or force.",
        category="Electronics",
        related=["sensor", "microcontroller"]
    ),

    "oscillator": topic(
        "An oscillator is an electronic circuit that generates "
        "a periodic signal, such as a sine wave or square wave.",
        category="Electronics",
        related=["frequency", "integrated circuit"]
    ),

    "rectifier": topic(
        "A rectifier converts alternating current (AC) into "
        "unidirectional or direct current (DC).",
        category="Electronics",
        related=["diode", "direct current"]
    ),

    # --------------------------------------------------------
    # EMBEDDED SYSTEMS
    # --------------------------------------------------------

    "embedded system": topic(
        "An embedded system is a computer system designed to "
        "perform a specific function within a larger device.",
        category="Embedded Systems",
        applications=["Automotive systems", "Medical equipment", "IoT devices"],
        related=["microcontroller", "firmware", "rtos"]
    ),

    "esp32": topic(
        "ESP32 is a family of microcontrollers with wireless "
        "connectivity. It is widely used in embedded systems and IoT.",
        category="Embedded Systems",
        applications=["IoT", "Wireless communication", "Embedded AI"],
        related=["microcontroller", "gpio", "i2s"]
    ),

    "arduino": topic(
        "Arduino is an open-source electronics platform used "
        "for programming microcontrollers and building projects.",
        category="Embedded Systems",
        related=["microcontroller", "gpio", "c programming"]
    ),

    "internet of things": topic(
        "The Internet of Things (IoT) connects physical devices "
        "to networks so they can exchange data.",
        aliases=["iot"],
        category="Embedded Systems",
        related=["esp32", "sensor", "wifi"]
    ),

    "firmware": topic(
        "Firmware is software stored in an electronic device "
        "that controls its hardware functions.",
        category="Embedded Systems",
        related=["embedded system", "microcontroller"]
    ),

    "gpio": topic(
        "GPIO stands for General Purpose Input/Output. These "
        "microcontroller pins can be configured as inputs or outputs.",
        aliases=["general purpose input output"],
        category="Embedded Systems",
        related=["esp32", "microcontroller"]
    ),

    "i2c": topic(
        "I2C is a serial communication protocol that commonly "
        "uses two signal lines: SDA for data and SCL for clock.",
        aliases=["inter integrated circuit"],
        category="Embedded Systems",
        related=["spi", "uart"]
    ),

    "spi": topic(
        "SPI is a synchronous serial communication protocol "
        "commonly used to connect microcontrollers with peripherals.",
        aliases=["serial peripheral interface"],
        category="Embedded Systems",
        related=["i2c", "uart"]
    ),

    "uart": topic(
        "UART is a serial communication method that transmits "
        "data between devices using transmit and receive lines.",
        aliases=["universal asynchronous receiver transmitter"],
        category="Embedded Systems",
        related=["i2c", "spi"]
    ),

    "i2s": topic(
        "I2S is a serial bus interface commonly used to transfer "
        "digital audio data between electronic devices.",
        aliases=["inter ic sound"],
        category="Embedded Systems",
        related=["esp32", "sensor"]
    ),

    "bluetooth": topic(
        "Bluetooth is a short-range wireless communication "
        "technology used to exchange data between devices.",
        category="Embedded Systems",
        related=["wifi", "esp32"]
    ),

    "wifi": topic(
        "Wi-Fi is a wireless networking technology that allows "
        "devices to communicate over a wireless network.",
        aliases=["wi fi"],
        category="Embedded Systems",
        related=["bluetooth", "esp32"]
    ),

    "rtos": topic(
        "A Real-Time Operating System (RTOS) manages tasks and "
        "resources while providing predictable timing behavior.",
        aliases=["real time operating system"],
        category="Embedded Systems",
        related=["embedded system", "firmware"]
    ),

    "interrupt": topic(
        "An interrupt is a signal that temporarily causes a "
        "processor to pause its current task and handle an event.",
        category="Embedded Systems",
        related=["microcontroller", "rtos"]
    ),

    # --------------------------------------------------------
    # PROGRAMMING AND DIGITAL DESIGN
    # --------------------------------------------------------

    "c programming": topic(
        "C is a general-purpose programming language widely "
        "used in embedded systems and low-level software.",
        aliases=["c language"],
        category="Programming",
        related=["python", "firmware", "microcontroller"]
    ),

    "python": topic(
        "Python is a high-level programming language known "
        "for readable syntax and a wide range of applications.",
        category="Programming",
        related=["machine learning", "algorithm"]
    ),

    "verilog": topic(
        "Verilog is a hardware description language used "
        "to describe and model digital electronic circuits.",
        category="Digital Design",
        related=["systemverilog", "fpga", "digital logic"]
    ),

    "systemverilog": topic(
        "SystemVerilog is a hardware description and verification "
        "language used in digital IC design.",
        aliases=["system verilog"],
        category="Digital Design",
        related=["verilog", "fpga"]
    ),

    "digital logic": topic(
        "Digital logic is the foundation of digital circuits. "
        "It uses binary values 0 and 1 to represent information.",
        category="Digital Design",
        related=["logic gates", "flip flop", "fpga"]
    ),

    "logic gates": topic(
        "Logic gates are basic digital circuit building blocks. "
        "Common types include AND, OR, NOT, NAND, NOR and XOR.",
        aliases=["logic gate"],
        category="Digital Design",
        related=["digital logic", "boolean algebra"]
    ),

    "fpga": topic(
        "An FPGA is a Field Programmable Gate Array. It is a "
        "reconfigurable integrated circuit used to implement "
        "digital hardware designs.",
        aliases=["field programmable gate array"],
        category="Digital Design",
        related=["verilog", "systemverilog", "digital logic"]
    ),

    "binary number system": topic(
        "The binary number system uses only two digits, 0 and 1. "
        "It is the basic number system used by digital computers.",
        aliases=["binary"],
        category="Digital Design",
        related=["digital logic", "logic gates"]
    ),

    "flip flop": topic(
        "A flip-flop is a digital circuit that stores one bit "
        "of binary information.",
        aliases=["flipflop"],
        category="Digital Design",
        related=["digital logic", "register"]
    ),

    "multiplexer": topic(
        "A multiplexer is a digital circuit that selects one "
        "of several input signals and forwards it to a single output.",
        aliases=["mux"],
        category="Digital Design",
        related=["digital logic", "logic gates"]
    ),

    "register": topic(
        "A register is a group of digital storage elements "
        "used to temporarily store binary data.",
        category="Digital Design",
        related=["flip flop", "microprocessor"]
    ),

    "algorithm": topic(
        "An algorithm is a finite sequence of well-defined steps "
        "used to solve a problem or perform a task.",
        category="Programming",
        related=["python", "c programming"]
    ),

    # --------------------------------------------------------
    # EDGE AI AND MACHINE LEARNING
    # --------------------------------------------------------

    "artificial intelligence": topic(
        "Artificial Intelligence (AI) is the field of creating "
        "computer systems that perform tasks involving learning, "
        "reasoning or pattern recognition.",
        aliases=["ai"],
        category="Artificial Intelligence",
        related=["machine learning", "deep learning", "edge ai"]
    ),

    "machine learning": topic(
        "Machine learning is a field of AI where computers learn "
        "patterns from data to make predictions or decisions.",
        aliases=["ml"],
        category="Artificial Intelligence",
        related=["artificial intelligence", "deep learning"]
    ),

    "deep learning": topic(
        "Deep learning is a branch of machine learning that uses "
        "neural networks with multiple processing layers.",
        category="Artificial Intelligence",
        related=["machine learning", "neural network"]
    ),

    "edge ai": topic(
        "Edge AI means processing AI workloads close to where "
        "data is collected, often directly on a local device.",
        aliases=["edge artificial intelligence"],
        category="Edge AI",
        applications=["Smart sensors", "Robotics", "Embedded devices"],
        related=["tinyml", "machine learning"]
    ),

    "tinyml": topic(
        "TinyML is the use of machine learning models on small, "
        "resource-constrained devices such as microcontrollers.",
        category="Edge AI",
        applications=["Sound recognition", "Sensor classification", "Embedded intelligence"],
        related=["edge ai", "tensorflow lite micro", "quantization"]
    ),

    "tensorflow lite micro": topic(
        "TensorFlow Lite for Microcontrollers is a framework "
        "for running machine learning models on microcontrollers "
        "and other resource-constrained devices.",
        aliases=["tensorflow lite for microcontrollers", "tflite micro"],
        category="Edge AI",
        related=["tinyml", "quantization", "inference"]
    ),

    "neural network": topic(
        "A neural network is a machine learning model inspired "
        "by interconnected processing units. It learns patterns "
        "from training data.",
        category="Artificial Intelligence",
        related=["deep learning", "machine learning"]
    ),

    "classification": topic(
        "Classification is a machine learning task that assigns "
        "an input to one of several predefined categories.",
        category="Artificial Intelligence",
        related=["prediction", "training data"]
    ),

    "prediction": topic(
        "In machine learning, prediction means using a trained "
        "model to estimate an output from input data.",
        category="Artificial Intelligence",
        related=["classification", "inference"]
    ),

    "training data": topic(
        "Training data is the collection of examples used to "
        "teach a machine learning model to recognize patterns.",
        category="Artificial Intelligence",
        related=["dataset", "machine learning"]
    ),

    "dataset": topic(
        "A dataset is an organized collection of data used "
        "for analysis, software development or machine learning.",
        category="Artificial Intelligence",
        related=["training data", "classification"]
    ),

    "feature extraction": topic(
        "Feature extraction transforms raw data into useful "
        "measurements or representations that a machine learning "
        "model can use.",
        category="Artificial Intelligence",
        related=["mfcc", "audio classification"]
    ),

    "mfcc": topic(
        "Mel-Frequency Cepstral Coefficients (MFCCs) are audio "
        "features commonly used in speech and sound classification.",
        aliases=["mel frequency cepstral coefficients"],
        category="Edge AI",
        related=["feature extraction", "audio classification"]
    ),

    "audio classification": topic(
        "Audio classification is the process of assigning an "
        "audio recording to a category based on its sound features.",
        category="Edge AI",
        related=["mfcc", "tinyml"]
    ),

    "inference": topic(
        "Inference is the process of using a trained machine "
        "learning model to generate predictions from new input data.",
        category="Artificial Intelligence",
        related=["prediction", "tinyml"]
    ),

    "quantization": topic(
        "Quantization reduces the numerical precision of model "
        "weights and operations. It can reduce model size and "
        "computational requirements.",
        category="Edge AI",
        related=["tinyml", "tensorflow lite micro"]
    ),

    "quantum computing": topic(
        "Quantum computing uses quantum bits (qubits) and "
        "quantum-mechanical principles to process information.",
        category="Computing",
        related=["qubit"]
    ),

    "qubit": topic(
        "A qubit is the basic unit of quantum information. "
        "It can be prepared in a quantum superposition of states.",
        category="Computing",
        related=["quantum computing"]
    )
}


# ============================================================
# 4. BUILD ALIAS DATABASE
# ============================================================

ALIAS_DATABASE = {}

for main_keyword, details in KNOWLEDGE.items():

    ALIAS_DATABASE[main_keyword] = main_keyword

    for alias in details["aliases"]:
        ALIAS_DATABASE[normalize_text(alias)] = main_keyword


# ============================================================
# 5. INTENT DETECTION
# ============================================================

INTENT_PATTERNS = {

    "working": [
        "how does it work",
        "how it works",
        "working principle",
        "principle of operation",
        "how does",
        "working of"
    ],

    "formula": [
        "formula",
        "equation",
        "mathematical expression"
    ],

    "applications": [
        "applications",
        "application",
        "where is it used",
        "uses of",
        "real world uses"
    ],

    "advantages": [
        "advantages",
        "benefits",
        "strengths"
    ],

    "disadvantages": [
        "disadvantages",
        "limitations",
        "drawbacks"
    ],

    "related": [
        "related topics",
        "related concepts",
        "similar topics"
    ],

    "definition": [
        "what is",
        "define",
        "meaning of",
        "definition of",
        "explain",
        "describe",
        "tell me about"
    ]
}


def detect_intent(question):

    text = normalize_text(question)

    for intent, phrases in INTENT_PATTERNS.items():

        for phrase in phrases:

            if phrase in text:
                return intent

    return "definition"


# ============================================================
# 6. EXACT TOPIC MATCHING
# ============================================================

def find_exact_match(text):

    matches = []

    for alias, main_keyword in ALIAS_DATABASE.items():

        pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

        if re.search(pattern, text):

            matches.append((len(alias), main_keyword))

    if matches:

        matches.sort(reverse=True)

        return matches[0][1]

    return None


# ============================================================
# 7. FUZZY TOPIC MATCHING
# ============================================================

def find_fuzzy_match(text):

    terms = extract_terms(text)

    if not terms:
        return None

    best_topic = None
    best_score = 0.0

    for alias, main_keyword in ALIAS_DATABASE.items():

        alias_terms = alias.split()

        # Compare individual words for spelling errors
        if len(alias_terms) == 1:

            for word in terms:

                score = SequenceMatcher(
                    None,
                    word,
                    alias
                ).ratio()

                # Avoid matching very short words fuzzily
                if len(alias) >= 5 and score > best_score:

                    best_score = score
                    best_topic = main_keyword

        # Compare multi-word topic coverage
        else:

            matched = sum(
                1 for word in alias_terms if word in terms
            )

            coverage = matched / len(alias_terms)

            if coverage >= 0.75:

                score = 0.85 + (coverage * 0.1)

                if score > best_score:

                    best_score = score
                    best_topic = main_keyword

    if best_score >= 0.84:
        return best_topic

    return None


# ============================================================
# 8. MAIN TOPIC MATCHING
# ============================================================

def find_topic(question):

    text = normalize_text(question)

    # First try exact matching
    exact = find_exact_match(text)

    if exact:
        return exact

    # Then try fuzzy matching
    fuzzy = find_fuzzy_match(text)

    if fuzzy:
        return fuzzy

    return None


# ============================================================
# 9. ANSWER GENERATION
# ============================================================

def generate_answer(main_keyword, intent="definition"):

    details = KNOWLEDGE[main_keyword]

    field = details.get(intent)

    if intent == "related":

        related = details["related"]

        if related:
            return (
                "Related topics for "
                + main_keyword
                + ":\n- "
                + "\n- ".join(related)
            )

        return "No related topics are currently stored."

    if field:

        if isinstance(field, list):

            return "\n".join(
                "- " + item for item in field
            )

        return field

    if intent != "definition":

        return (
            "EdgeMind has the definition of "
            + main_keyword
            + ", but does not yet have a verified "
            + intent
            + " explanation for this topic."
        )

    return details["definition"]


# ============================================================
# 10. COMPARISON ENGINE
# ============================================================

def compare_topics(question):

    text = normalize_text(question)

    if "compare" not in text:
        return None

    matches = []

    for alias, main_keyword in ALIAS_DATABASE.items():

        pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

        if re.search(pattern, text) and main_keyword not in matches:
            matches.append(main_keyword)

    if len(matches) < 2:
        return None

    first = matches[0]
    second = matches[1]

    return (
        f"COMPARISON\n\n"
        f"{first.upper()}\n"
        f"{KNOWLEDGE[first]['definition']}\n\n"
        f"{second.upper()}\n"
        f"{KNOWLEDGE[second]['definition']}"
    )


# ============================================================
# 11. MAIN QUESTION ANSWERING FUNCTION
# ============================================================

def answer_question(question):

    if not isinstance(question, str):
        return None

    if not question.strip():
        return None

    # Comparison first
    comparison = compare_topics(question)

    if comparison:
        return comparison

    # Find topic
    main_keyword = find_topic(question)

    if main_keyword is None:
        return None

    # Detect intent
    intent = detect_intent(question)

    # Generate answer
    answer = generate_answer(main_keyword, intent)

    return (
        f"Topic: {main_keyword.title()}\n"
        f"Category: {KNOWLEDGE[main_keyword]['category']}\n\n"
        f"{answer}"
    )


# ============================================================
# 12. DATABASE UTILITIES
# ============================================================

def get_knowledge_count():

    return len(KNOWLEDGE)


def get_available_topics():

    return sorted(KNOWLEDGE.keys())


def get_categories():

    return sorted(
        set(
            details["category"]
            for details in KNOWLEDGE.values()
        )
    )


def search_topics(keyword):

    query = normalize_text(keyword)

    if not query:
        return []

    return [
        name for name in KNOWLEDGE
        if query in name
    ]


def get_topic_details(keyword):

    normalized = normalize_text(keyword)

    main_keyword = ALIAS_DATABASE.get(normalized)

    if main_keyword is None:
        return None

    return KNOWLEDGE[main_keyword]
