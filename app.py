
import streamlit as st
import re
from PIL import Image
import torch
from transformers import AutoImageProcessor, AutoModelForImageClassification
MODEL_NAME = "NeuronZero/CXR-Classifier"

@st.cache_resource
def load_ai_model():
    processor = AutoImageProcessor.from_pretrained(MODEL_NAME)
    model = AutoModelForImageClassification.from_pretrained(MODEL_NAME)

    model.eval()

    return processor, model

st.set_page_config(
    page_title="DiseaseLens | AI X-ray Assistant",
    page_icon="🩺",
    layout="wide"
)


st.markdown("""
<style>

.stApp {
    background-color: #0b1220;
    color: #ffffff;
}

h1, h2, h3 {
    color: #60a5fa;
}

p, label {
    color: #e2e8f0;
}

[data-testid="stSidebar"] {
    background-color: #111c2e;
}

.stChatMessage {
    background-color: #17243a;
    border-radius: 12px;
}

.stButton button {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


st.title("🩺 DiseaseLens")

st.subheader("AI-Assisted Chest X-ray Analysis")


st.caption(
    "Your educational AI research assistant | Class 12 Capstone Project"
)

st.divider()

st.subheader("📊 Project Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("AI Model", "1", "Pretrained")

with col2:
    st.metric("Classification Classes", "2", "Normal / Pneumonia")

with col3:
    st.metric("Application Pages", "3", "Interactive")

st.divider()


st.divider()


with st.sidebar:

    st.title("🩺 DiseaseLens")

    st.write("AI Capstone Project")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Chatbot",
            "X-ray Analysis",
            "About Project"
        ]
    )

    st.divider()

    st.info(
        "DiseaseLens is an educational prototype "
        "and is not a medical diagnostic tool."
    )


def chatbot_response(prompt):

    question = prompt.lower().strip()
    question = re.sub(r"[^\w\s]", "", question)
    question = re.sub(r"\s+", " ", question).strip()

    words = set(question.split())

    # 1. Greetings
    if words.intersection({"hello", "hi", "hey", "hii"}):
        return (
            "Hello! Welcome to DiseaseLens! 🩺\n\n"
            "I am your project assistant. Ask me about "
            "pneumonia, chest X-rays, AI, project workflow "
            "or technologies."
        )

    # Specific project questions

    elif any(x in question for x in [
        "which ai model",
        "what ai model",
        "model does diseaselens use",
        "name of the model"
    ]):
        return (
            "**AI Model Used:** NeuronZero/CXR-Classifier.\n\n"
            "DiseaseLens uses a pretrained image-classification "
            "model integrated through Hugging Face Transformers "
            "and PyTorch.\n\n"
            "It produces classification scores for Normal "
            "and Pneumonia categories."
        )

    elif "streamlit" in words:
        return (
            "**Why did we use Streamlit?**\n\n"
            "Streamlit allows us to build an interactive "
            "web application using Python without needing "
            "to develop a separate frontend with HTML, CSS "
            "and JavaScript.\n\n"
            "It provides useful components such as image "
            "uploaders, buttons, metrics and interactive layouts."
        )
    elif "pytorch" in question:
        return (
            "**Why does DiseaseLens use PyTorch?**\n\n"
            "PyTorch is an open-source Python framework "
            "used for machine learning and deep learning.\n\n"
            "DiseaseLens uses PyTorch to run its pretrained "
            "NeuronZero/CXR-Classifier model and generate "
            "predictions from chest X-ray images.\n\n"
            "It also handles model computations and helps "
            "process the classification outputs."
        )

    elif "confidence" in words and "accuracy" in words:
        return (
            "**Confidence vs Accuracy:**\n\n"
            "• Model confidence is the score assigned by "
            "the model to its prediction for an individual image.\n\n"
            "• Accuracy measures how many predictions are "
            "correct across a labelled test dataset.\n\n"
            "A model can give a high-confidence prediction "
            "and still be wrong."
        )

    elif any(x in question for x in [
        "replace a doctor",
        "replace doctors",
        "medical diagnosis",
        "can i trust the prediction"
    ]):
        return (
            "**No. DiseaseLens cannot replace a doctor.**\n\n"
            "It is an educational AI project, not a clinically "
            "validated diagnostic system.\n\n"
            "Its predictions can be incorrect and must not "
            "be used for diagnosis or treatment decisions."
        )

    elif any(x in question for x in [
        "limitations",
        "limitation",
        "weaknesses",
        "disadvantages"
    ]):
        return (
            "**Limitations of DiseaseLens:**\n\n"
            "1. It supports only its intended Normal and "
            "Pneumonia classification categories.\n\n"
            "2. It is not designed to detect bone fractures "
            "or other diseases.\n\n"
            "3. Predictions can be incorrect.\n\n"
            "4. Model scores are not clinically validated "
            "probabilities.\n\n"
            "5. Its clinical performance has not been "
            "established through independent validation.\n\n"
            "6. Grad-CAM is not currently implemented."
        )


    # 2. Project workflow (CHECK BEFORE PROJECT IDENTITY)
    elif any(x in question for x in [
        "how does this project work",
        "how does the project work",
        "how does diseaselens work",
        "how does disease lens work",
        "how this project works",
        "working process",
        "project workflow",
        "workflow",
        "steps involved"
    ]):
        return (
            "**How DiseaseLens Works:**\n\n"
            "1. The user uploads a frontal chest X-ray image.\n\n"
            "2. The application loads and preprocesses the image.\n\n"
            "3. The pretrained AI model analyzes the image.\n\n"
            "4. The model generates scores for Normal and Pneumonia.\n\n"
            "5. DiseaseLens displays the predicted class and scores.\n\n"
            "6. The user can download an analysis summary.\n\n"
            "**Note:** Grad-CAM visualization is a planned "
            "feature and is not currently implemented."
        )

    # 3. Project objectives
    elif any(x in question for x in [
        "objective", "objectives", "purpose",
        "aim", "aims", "goal", "goals"
    ]):
        return (
            "**Objectives of DiseaseLens:**\n\n"
            "1. Demonstrate AI-based chest X-ray classification.\n\n"
            "2. Explore Normal and Pneumonia dataset labels.\n\n"
            "3. Understand Explainable AI using Grad-CAM.\n\n"
            "4. Study AI model evaluation metrics.\n\n"
            "5. Develop an easy-to-use web application."
        )

    # 4. Project identity
    elif any(x in question for x in [
        "what is diseaselens",
        "what is disease lens",
        "tell me about diseaselens",
        "describe diseaselens",
        "what is this project",
        "describe this project",
        "tell me about your project"
    ]):
        return (
            "**DiseaseLens** is an AI-Assisted Chest X-ray "
            "Analysis project developed for a Class 12 AI Capstone.\n\n"
            "It focuses on two research dataset categories:\n\n"
            "• Normal\n"
            "• Pneumonia\n\n"
            "The project combines image classification, "
            "Explainable AI and model evaluation."
        )
            
    # 5. Pneumonia
    elif "pneumonia" in words:
        return (
            "**Pneumonia** is an infection that causes "
            "inflammation in the air sacs of the lungs.\n\n"
            "DiseaseLens explores AI classification of "
            "chest X-ray images labelled Normal or Pneumonia "
            "in a research dataset.\n\n"
            "This project is not a medical diagnostic tool."
        )

    # 6. Technologies
    elif any(x in words for x in [
        "technology", "technologies", "python",
        "streamlit", "tensorflow",
        "framework", "software"
    ]):
        return (
            "**Technologies Used in DiseaseLens:**\n\n"
            "1. Python – Main programming language.\n"
            "2. Streamlit – Web application interface.\n"
            "3. PyTorch – Runs the pretrained AI model.\n"
            "4. Hugging Face Transformers – Loads the pretrained model.\n"
            "5. Pillow (PIL) – Opens and processes uploaded images.\n\n"
            "**Proposed Technologies:**\n"
            "Grad-CAM, OpenCV, Matplotlib and SQLite "
            "may be explored for future improvements.\n\n"
            "TensorFlow is an alternative framework and is "
            "not currently used."
        )
            # Pretrained model and library explanations

    elif "pretrained model" in question:
        return (
            "**Pretrained Model:**\n\n"
            "A pretrained model is an AI model that has "
            "already learned patterns from a dataset before "
            "being used in an application.\n\n"
            "DiseaseLens uses the NeuronZero/CXR-Classifier "
            "pretrained model for chest X-ray classification."
        )

    elif "hugging face" in question:
        return (
            "**Hugging Face:**\n\n"
            "Hugging Face provides tools and libraries for "
            "using pretrained AI models.\n\n"
            "DiseaseLens uses its Transformers library to "
            "load the image processor and classification model."
        )

    # Specific AI concept explanations

    elif "machine learning" in question:
        return (
            "**Machine Learning (ML)** is a branch of AI "
            "that enables computers to learn patterns from "
            "data and make predictions without being explicitly "
            "programmed for every task.\n\n"
            "In DiseaseLens, a pretrained model uses patterns "
            "learned from images to classify chest X-rays."
        )

    elif "deep learning" in question:
        return (
            "**Deep Learning** is a type of machine learning "
            "that uses multi-layered artificial neural networks "
            "to learn complex patterns from data.\n\n"
            "It is commonly used in image recognition and "
            "medical image research."
        )

    elif "cnn" in words or "convolutional neural network" in question:
        return (
            "**CNN (Convolutional Neural Network)** is a type "
            "of deep learning architecture commonly used for "
            "image analysis.\n\n"
            "It learns visual features such as edges, shapes "
            "and textures through convolutional layers.\n\n"
            "CNNs are widely used in image classification."
        )

    elif "image classification" in question:
        return (
            "**Image Classification** is the process of "
            "assigning an image to one of the categories "
            "supported by an AI model.\n\n"
            "DiseaseLens demonstrates this by classifying "
            "supported chest X-ray images into Normal or "
            "Pneumonia categories."
        )


    # 7. Artificial Intelligence
    elif any(x in question for x in [
        "artificial intelligence",
        "machine learning",
        "deep learning"
    ]) or "cnn" in words:
        return (
            "DiseaseLens explores Artificial Intelligence "
            "and Deep Learning for chest X-ray classification.\n\n"
            "A Convolutional Neural Network (CNN) can learn "
            "visual patterns from labelled images and classify "
            "new images."
        )

    # 8. Grad-CAM
    elif any(x in question for x in [
        "gradcam", "grad cam", "heatmap",
        "explainability"
    ]):
        return (
            "**Grad-CAM** stands for Gradient-weighted "
            "Class Activation Mapping.\n\n"
            "It creates a heatmap showing image regions "
            "that influenced an AI model's prediction.\n\n"
            "It is an explanation aid, not proof of disease."
        )

    # 9. Model evaluation
    elif any(x in question for x in [
        "accuracy", "precision", "sensitivity",
        "specificity", "performance", "metrics",
        "evaluation", "auc", "recall"
    ]) or "f1 score" in question or "confusion matrix" in question:
        return (
            "**Model Evaluation Metrics:**\n\n"
            "• Accuracy\n"
            "• Precision\n"
            "• Sensitivity (Recall)\n"
            "• Specificity\n"
            "• F1 Score\n"
            "• ROC-AUC\n"
            "• Confusion Matrix\n\n"
            "Actual values must be calculated by testing "
            "a trained model on a held-out dataset."
        )

    # 10. Dataset
    elif any(x in words for x in [
        "dataset", "data", "training", "images"
    ]):
        return (
            "DiseaseLens is designed to use a public "
            "chest X-ray research dataset with Normal "
            "and Pneumonia labels.\n\n"
            "The data should be divided into training, "
            "validation and testing sets."
        )

    # 11. Medical safety
    elif any(x in question for x in [
        "diagnosis", "diagnose", "doctor",
        "treatment", "limitations", "limitation",
        "medical advice", "safety"
    ]):
        return (
            "DiseaseLens is an educational AI prototype. "
            "Its predictions may be incorrect and must "
            "not be used for medical diagnosis or treatment. "
            "Healthcare decisions require qualified "
            "medical professionals."
        )

    # 12. Default response
    else:
        return (
            "I'm your DiseaseLens project assistant! 🩺\n\n"
            "I can help you with:\n\n"
            "• DiseaseLens project information\n"
            "• Project objectives and workflow\n"
            "• Pneumonia\n"
            "• Artificial Intelligence\n"
            "• Technologies\n"
            "• Grad-CAM\n"
            "• Model evaluation\n\n"
            "Please try asking your question differently."
        )



# ==========================================
# 6. CHATBOT PAGE
# ==========================================

if page == "Chatbot":

    st.header("💬 DiseaseLens AI Assistant")

    st.markdown(
        """
        Welcome to your AI research assistant! 🩺

        Ask me about chest X-rays, pneumonia, artificial
        intelligence, project workflow and model evaluation.
        """
    )

    st.markdown("### 💡 Suggested Questions")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        - What is DiseaseLens?
        - What is pneumonia?
        - How does the project work?
        - What are the objectives?
        """)

    with col2:
        st.markdown("""
        - What is a CNN?
        - What is Grad-CAM?
        - Which technologies are used?
        - How is model accuracy evaluated?
        """)

    st.divider()

    # Initialize chat history
    if "messages" not in st.session_state:

        st.session_state.messages = [
            {
                "role": "assistant",
                "content": (
                    "Hello! 👋 Welcome to DiseaseLens.\n\n"
                    "I can answer questions about pneumonia, "
                    "AI classification, project workflow and more."
                )
            }
        ]

    # Clear chat button
    if st.button("🗑️ Clear Chat"):

        st.session_state.messages = []

        st.rerun()

    # Display chat history
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    # User input
    prompt = st.chat_input(
        "Ask me anything about DiseaseLens..."
    )

    if prompt:

        # Save user message
        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        # Generate chatbot response
        answer = chatbot_response(prompt)

        # Save assistant response
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        st.rerun()

# ==========================================
# 7. X-RAY ANALYSIS PAGE
# ==========================================

elif page == "X-ray Analysis":

    st.header("🩻 Chest X-ray Analysis")

    with st.expander("📖 How to Use DiseaseLens"):

        st.markdown("""
        **Follow these steps:**

        1. Upload a frontal chest X-ray image.
        2. Check the image preview.
        3. Click the **Analyze X-ray** button.
        4. Wait for the AI model to process the image.
        5. View the predicted class and class-wise scores.
        6. Download the analysis summary if needed.

        **Important:** DiseaseLens is an educational project.
        Its predictions are not medical diagnoses and must not
        be used for healthcare decisions.
        """)

    st.write(
        "Upload a chest X-ray image for AI-based "
        "research classification."
    )

    uploaded_file = st.file_uploader(
        "Choose a chest X-ray image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        try:

            image = Image.open(uploaded_file).convert("RGB")

            st.image(
                image,
                caption="Uploaded Chest X-ray",
                width=450
            )

            st.success("Image uploaded successfully!")

            st.info(
                "For this demonstration, upload only frontal chest X-ray "
                "images. Arm X-rays, leg X-rays, photographs and other "
                "image types are not supported."
            )

            if st.button("🔍 Analyze X-ray"):

                with st.spinner("Analyzing image..."):

                    processor, model = load_ai_model()

                    inputs = processor(
                        images=image,
                        return_tensors="pt"
                    )

                    with torch.no_grad():
                        outputs = model(**inputs)

                    probabilities = torch.softmax(
                        outputs.logits,
                        dim=1
                    )[0]

                    predicted_index = probabilities.argmax().item()

                    predicted_label = model.config.id2label[
                        predicted_index
                    ]

                    confidence = (
                        probabilities[predicted_index].item() * 100
                    )

                st.divider()

                st.subheader("AI Classification Result")

                if "pneumonia" in predicted_label.lower():
                    st.error(f"Prediction: {predicted_label}")
                else:
                    st.success(f"Prediction: {predicted_label}")

                st.metric(
                    label="Highest Model Score",
                    value=f"{confidence:.2f}%"
                )

                st.divider()

                st.subheader("Class-wise Scores")

                for index, score in enumerate(probabilities):

                    label = model.config.id2label[index]
                    percentage = score.item() * 100

                    st.write(
                        f"**{label} — {percentage:.2f}%**"
                    )

                    st.progress(float(score.item()))

                st.caption(
                    "Scores represent the model's classification output, "
                    "not clinically validated probabilities."
                )

                report = f"""
DISEASELENS - AI RESEARCH SUMMARY
=================================

Image: {uploaded_file.name}

Predicted Class: {predicted_label}

Highest Model Score: {confidence:.2f}%

CLASS-WISE SCORES:
"""

                for index, score in enumerate(probabilities):

                    label = model.config.id2label[index]
                    percentage = score.item() * 100

                    report += f"\n{label}: {percentage:.2f}%"

                report += """

DISCLAIMER:
This is an educational AI research output.
It is not a medical diagnosis and must not
be used for healthcare decisions.
"""

                st.download_button(
                    label="📥 Download Analysis Summary",
                    data=report,
                    file_name="DiseaseLens_Analysis.txt",
                    mime="text/plain"
                )

                st.warning(
                    "Experimental research output only. "
                    "This is not a medical diagnosis and "
                    "must not be used for healthcare decisions."
                )

        except Exception as e:

            st.error(
                f"Unable to analyze the image: {e}"
            )

# ==========================================
# 8. ABOUT PROJECT PAGE
# ==========================================

elif page == "About Project":

    st.header("📚 About DiseaseLens")

    st.markdown("""
    ### AI-Assisted Chest X-ray Analysis

    DiseaseLens is an educational AI capstone project
    that explores the use of deep learning for chest
    X-ray image classification.

    The project uses a pretrained image-classification
    model to explore two research categories:
    **Normal** and **Pneumonia**.
    """)

    st.divider()

    st.subheader("🎯 Project Objectives")

    col1, col2 = st.columns(2)

    with col1:
        st.info("🩻 Explore chest X-ray classification")
        st.info("🤖 Understand artificial intelligence")

    with col2:
        st.info("📊 Display model classification scores")
        st.info("💻 Develop an interactive web application")

    st.divider()

    st.subheader("🛠️ Technologies Used")

    technologies = {
        "Python": "Main programming language",
        "Streamlit": "Web application interface",
        "PyTorch": "Deep learning framework",
        "Transformers": "Pretrained AI model integration",
        "Pillow": "Image loading and processing"
    }

    for technology, description in technologies.items():
        st.markdown(f"**{technology}** — {description}")

    st.divider()

    st.subheader("⚙️ Project Workflow")

    workflow = [
        "User uploads a chest X-ray image",
        "The application reads and preprocesses the image",
        "The pretrained AI model analyzes the image",
        "The model generates classification scores",
        "DiseaseLens displays the predicted class and scores",
        "The user can download an analysis summary"
    ]

    for number, step in enumerate(workflow, start=1):
        st.markdown(f"**Step {number}.** {step}")

    st.divider()

    st.subheader("🧠 Artificial Intelligence")

    st.write("""
    DiseaseLens uses a pretrained image-classification
    model. The model processes an image and produces
    scores for its supported classification categories.

    These outputs demonstrate an AI image-classification
    workflow. They do not establish clinical accuracy.
    """)

    st.divider()

    st.subheader("⚠️ Limitations")

    st.warning("""
    - The model is intended for its supported chest X-ray
      classification task.
    - It is not designed to detect bone fractures.
    - Predictions can be incorrect.
    - Model scores are not clinically validated probabilities.
    - This application must not be used for diagnosis,
      screening or treatment decisions.
    """)

    st.success(
        "DiseaseLens is an educational AI project "
        "developed for a Class 12 Capstone demonstration."
    )



# ==========================================
# 9. FOOTER
# ==========================================

st.divider()

st.caption(
    "DiseaseLens | Class 12 Artificial Intelligence Capstone Project"
)

st.caption(
    "Educational prototype | Not a medical diagnostic tool"
)
