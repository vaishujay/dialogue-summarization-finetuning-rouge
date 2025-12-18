import streamlit as st
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer, GenerationConfig
from datasets import load_dataset
import torch

# Page config
st.set_page_config(
    page_title="Dialogue Summarization AI",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern UI
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    .stTextArea textarea {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        font-family: 'Courier New', monospace;
    }
    .summary-box {
        background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
        padding: 20px;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 10px 0;
    }
    .example-box {
        background: #f8f9fa;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
        border: 1px solid #e0e0e0;
    }
    .metric-card {
        background: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Cache model loading
@st.cache_resource
def load_model():
    """Load the FLAN-T5 model and tokenizer"""
    model_name = 'google/flan-t5-base'
    with st.spinner('🚀 Loading AI model... This may take a minute on first run.'):
        model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
        tokenizer = AutoTokenizer.from_pretrained(model_name, use_fast=True)
    return model, tokenizer

@st.cache_data
def load_example_dialogues():
    """Load example dialogues from the dataset"""
    dataset = load_dataset("knkarthick/dialogsum", split="test")
    examples = []
    for i in [40, 200, 80]:  # Select a few diverse examples
        examples.append({
            'dialogue': dataset[i]['dialogue'],
            'summary': dataset[i]['summary']
        })
    return examples

def generate_summary(model, tokenizer, dialogue, prompt_type, temperature=0.7, max_tokens=50):
    """Generate summary based on prompt type"""
    
    # Construct prompt based on type
    if prompt_type == "Zero-Shot (Direct)":
        prompt = dialogue
    elif prompt_type == "Zero-Shot (Instructed)":
        prompt = f"""Summarize the following conversation.
{dialogue}
Summary:
"""
    elif prompt_type == "Zero-Shot (Question)":
        prompt = f"""Dialogue:
{dialogue}
What was going on?
"""
    
    # Tokenize and generate
    inputs = tokenizer(prompt, return_tensors='pt', max_length=512, truncation=True)
    
    # Generation config
    gen_config = GenerationConfig(
        max_new_tokens=max_tokens,
        do_sample=temperature > 0,
        temperature=temperature if temperature > 0 else None,
        num_beams=1
    )
    
    with torch.no_grad():
        outputs = model.generate(
            inputs['input_ids'],
            generation_config=gen_config
        )
    
    summary = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return summary

# Main app
def main():
    # Header
    st.markdown('<h1 class="main-header">💬 Dialogue Summarization AI</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Transform conversations into concise summaries using Google\'s FLAN-T5 model</p>', unsafe_allow_html=True)
    
    # Load model
    try:
        model, tokenizer = load_model()
    except Exception as e:
        st.error(f"Error loading model: {str(e)}")
        st.info("💡 If this is a memory issue, try deploying on Hugging Face Spaces with GPU support.")
        return
    
    # Sidebar configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        prompt_type = st.selectbox(
            "Prompt Strategy",
            ["Zero-Shot (Direct)", "Zero-Shot (Instructed)", "Zero-Shot (Question)"],
            help="Different prompting strategies can produce different results"
        )
        
        st.divider()
        
        st.subheader("Generation Parameters")
        max_tokens = st.slider("Max Tokens", 10, 200, 50, help="Maximum length of generated summary")
        temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.1, help="Higher = more creative, Lower = more focused")
        
        st.divider()
        
        st.markdown("### 📚 About")
        st.markdown("""
        This app demonstrates **prompt engineering** techniques for dialogue summarization.
        
        **Model**: FLAN-T5-base  
        **Dataset**: DialogSum  
        **Techniques**: Zero-shot prompting
        """)
    
    # Main content area
    tab1, tab2, tab3 = st.tabs(["✨ Summarize", "📋 Examples", "ℹ️ How It Works"])
    
    with tab1:
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader("📝 Input Dialogue")
            
            # Load examples for quick access
            examples = load_example_dialogues()
            
            # Example selector
            use_example = st.checkbox("Use example dialogue", value=False)
            
            if use_example:
                example_idx = st.selectbox(
                    "Select example",
                    range(len(examples)),
                    format_func=lambda x: f"Example {x+1}"
                )
                dialogue_input = examples[example_idx]['dialogue']
                st.markdown('<div class="example-box">', unsafe_allow_html=True)
                st.text_area(
                    "Dialogue",
                    value=dialogue_input,
                    height=300,
                    key="example_dialogue",
                    disabled=True
                )
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Show human summary for comparison
                st.info(f"**Human Summary**: {examples[example_idx]['summary']}")
            else:
                dialogue_input = st.text_area(
                    "Enter dialogue here (use #Person1#, #Person2#, etc.)",
                    height=300,
                    placeholder="""#Person1#: What time is it, Tom?
#Person2#: Just a minute. It's ten to nine by my watch.
#Person1#: Is it? I had no idea it was so late. I must be off now.
#Person2#: What's the hurry?
#Person1#: I must catch the nine-thirty train."""
                )
        
        with col2:
            st.subheader("✨ AI Summary")
            
            if st.button("🚀 Generate Summary", type="primary", use_container_width=True):
                if not dialogue_input.strip():
                    st.warning("Please enter a dialogue first!")
                else:
                    with st.spinner("Generating summary..."):
                        try:
                            summary = generate_summary(
                                model, tokenizer, dialogue_input,
                                prompt_type, temperature, max_tokens
                            )
                            
                            st.markdown('<div class="summary-box">', unsafe_allow_html=True)
                            st.markdown(f"### {summary}")
                            st.markdown('</div>', unsafe_allow_html=True)
                            
                            # Metrics
                            col_a, col_b, col_c = st.columns(3)
                            with col_a:
                                st.metric("Input Words", len(dialogue_input.split()))
                            with col_b:
                                st.metric("Summary Words", len(summary.split()))
                            with col_c:
                                compression = round(len(summary.split()) / len(dialogue_input.split()) * 100, 1)
                                st.metric("Compression", f"{compression}%")
                            
                        except Exception as e:
                            st.error(f"Error generating summary: {str(e)}")
    
    with tab2:
        st.subheader("📋 Example Dialogues")
        st.markdown("Here are some examples from the DialogSum dataset:")
        
        examples = load_example_dialogues()
        for i, example in enumerate(examples):
            with st.expander(f"Example {i+1}"):
                st.markdown("**Dialogue:**")
                st.markdown(f'<div class="example-box">{example["dialogue"]}</div>', unsafe_allow_html=True)
                st.markdown("**Human Summary:**")
                st.info(example['summary'])
    
    with tab3:
        st.subheader("ℹ️ How It Works")
        
        st.markdown("""
        ### 🎯 Prompt Engineering Strategies
        
        This app demonstrates three different **zero-shot prompting** strategies:
        
        1. **Direct**: Pass the dialogue directly without instructions
        2. **Instructed**: Explicitly ask the model to "Summarize the following conversation"
        3. **Question**: Frame the task as a question "What was going on?"
        
        ### 🧠 Model Architecture
        
        **FLAN-T5** is a fine-tuned version of T5 (Text-to-Text Transfer Transformer) that excels at:
        - Question Answering
        - Summarization
        - Translation
        - And more!
        
        ### 📊 Generation Parameters
        
        - **Max Tokens**: Controls the maximum length of the output
        - **Temperature**: Controls randomness (0 = deterministic, 1 = very creative)
        
        ### 🚀 Try It Yourself!
        
        Experiment with different prompting strategies and parameters to see how they affect the quality and style of summaries!
        """)

if __name__ == "__main__":
    main()
