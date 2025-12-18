# 🎓 Coursera AI Labs - Deployed Applications

Interactive web applications for Coursera's Generative AI course labs, deployed for public access.

## 🚀 Live Applications

### Lab 1: Dialogue Summarization AI
💬 **[Live Demo](#)** | [Source Code](./Lab1_app)

Transform conversations into concise summaries using Google's FLAN-T5 model and prompt engineering techniques.

**Features:**
- Multiple prompting strategies (Zero-shot, Instructed, Question-based)
- Adjustable generation parameters
- Real-time summarization
- Example dialogues from DialogSum dataset

---

### Lab 2: Model Comparison - Fine-tuned vs Pretrained
🔬 **[Live Demo](#)** | [Source Code](./Lab2_app)

Compare pretrained and fine-tuned models side-by-side to understand the impact of task-specific training.

**Features:**
- Side-by-side model comparison
- ROUGE metrics evaluation
- Batch evaluation mode
- Performance visualization

---

## 🛠️ Tech Stack

- **Framework**: Streamlit
- **Models**: Google FLAN-T5-base
- **Libraries**: Hugging Face Transformers, PyTorch
- **Dataset**: DialogSum (12,460 training dialogues)
- **Deployment**: Streamlit Cloud

## 📚 Course Information

These applications are based on labs from Coursera's **Generative AI with Large Language Models** course, demonstrating:
- Prompt engineering techniques
- Model fine-tuning
- Performance evaluation
- Production deployment

## 🏃 Running Locally

### Lab 1
```bash
cd Lab1_app
pip install -r requirements.txt
streamlit run app.py
```

### Lab 2
```bash
cd Lab2_app
pip install -r requirements.txt
streamlit run app.py
```

## 📖 What You'll Learn

### Lab 1: Prompt Engineering
- How different prompting strategies affect model outputs
- Zero-shot vs few-shot learning
- Generation parameter tuning (temperature, max tokens)

### Lab 2: Fine-tuning Impact
- Benefits of task-specific training
- Quantitative evaluation with ROUGE metrics
- Trade-offs between generalization and specialization

## 🎯 Use Cases

These tools can be applied to:
- **Customer Support**: Summarize support conversations
- **Meeting Notes**: Quick summaries of discussions
- **Research**: Analyze interview transcripts
- **Education**: Learn about LLMs and fine-tuning

## 📊 Model Details

- **Base Model**: `google/flan-t5-base` (~250M parameters)
- **Fine-tuning Dataset**: DialogSum
- **Training Framework**: Hugging Face Trainer
- **Evaluation**: ROUGE-1, ROUGE-2, ROUGE-L

## 🤝 Contributing

This is an educational project. Suggestions and improvements are welcome!

## 📄 License

Educational project based on Coursera course materials.

## 🙏 Acknowledgments

- Coursera and DeepLearning.AI for the course
- Google for FLAN-T5
- Hugging Face for transformers library
- DialogSum dataset creators
