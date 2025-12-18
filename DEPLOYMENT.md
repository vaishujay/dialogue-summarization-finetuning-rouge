# 🚀 Deployment Guide for Coursera AI Labs

## Quick Start - Deploy Your Apps in 3 Steps

### Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `coursera-ai-labs` (or your choice)
3. Set to **Public**
4. **Do NOT** check "Initialize with README" (we already have one)
5. Click **Create repository**

### Step 2: Push Your Code

Copy your new repository URL and run these commands:

```bash
cd "/Users/vaishnavirohitkulange/Documents/Coursera_classes copy"

# Add your GitHub repository (replace with YOUR URL)
git remote add origin https://github.com/YOUR_USERNAME/coursera-ai-labs.git

# Push the code
git branch -M main
git push -u origin main
```

### Step 3: Deploy to Streamlit Cloud

#### Deploy Lab 1 (Dialogue Summarization)
1. Go to https://share.streamlit.io
2. Click **"New app"**
3. Select your repository: `YOUR_USERNAME/coursera-ai-labs`
4. Branch: `main`
5. Main file path: `Lab1_app/app.py`
6. App URL (optional): choose a custom name like `dialogue-summarizer-lab1`
7. Click **"Deploy"** 🚀

#### Deploy Lab 2 (Model Comparison)
1. Click **"New app"** again
2. Select same repository
3. Branch: `main`
4. Main file path: `Lab2_app/app.py`
5. App URL: choose a name like `model-comparison-lab2`
6. Click **"Deploy"** 🚀

---

## 📝 What to Expect

### First Deployment
- ⏱️ **Time**: 5-10 minutes (downloads models)
- 📦 **Process**: Installs dependencies, downloads FLAN-T5 model (~1GB)
- ✅ **Success**: You'll see a public URL

### Subsequent Runs
- ⚡ **Faster**: Models are cached
- 🌐 **Public**: Anyone can access via URL
- 💤 **Sleep**: Apps sleep after inactivity, wake on access

---

## 🎯 Your Public URLs

After deployment, your apps will be available at:

```
Lab 1: https://YOUR-APP-NAME-lab1.streamlit.app
Lab 2: https://YOUR-APP-NAME-lab2.streamlit.app
```

**Update the READMEs** with these URLs once deployed!

---

## 🔧 Post-Deployment

### Update README with Live Links

1. Edit `/README.md`:
   ```markdown
   ### Lab 1: Dialogue Summarization AI
   💬 **[Live Demo](https://your-actual-url-lab1.streamlit.app)** | ...
   
   ### Lab 2: Model Comparison
   🔬 **[Live Demo](https://your-actual-url-lab2.streamlit.app)** | ...
   ```

2. Commit and push:
   ```bash
   git add README.md
   git commit -m "Add live demo URLs"
   git push
   ```

---

## 💡 Tips & Troubleshooting

### If Memory Issues Occur
- Streamlit Cloud free tier has ~1GB RAM
- **Solution**: Deploy to Hugging Face Spaces (has GPU)
- Or use smaller model: `google/flan-t5-small`

### App Performance
- First load is slow (downloading models)
- Use `@st.cache_resource` for models (already implemented ✅)
- Apps are faster after first run

### Monitoring
- Check app logs in Streamlit Cloud dashboard
- View analytics and usage stats
- Monitor resource usage

---

## 🌟 Share Your Work

Once deployed, share your apps:
- 📱 Social media
- 💼 LinkedIn portfolio
- 📧 Email to friends/colleagues
- 🎓 Add to resume/CV

Example post:
```
🚀 Just deployed my AI apps! 

🔹 Dialogue Summarizer: [URL]
🔹 Model Comparison: [URL]

Built with FLAN-T5, Streamlit, and Hugging Face 🤖
```

---

## 📚 Additional Resources

- [Streamlit Deployment Docs](https://docs.streamlit.io/streamlit-community-cloud/get-started/deploy-an-app)
- [Hugging Face Spaces](https://huggingface.co/docs/hub/spaces-overview)
- [FLAN-T5 Model Card](https://huggingface.co/google/flan-t5-base)

---

## ✅ Checklist

Before deploying, ensure:
- [x] Code committed to Git
- [x] Dependencies listed in requirements.txt
- [x] README files created
- [x] .gitignore configured
- [ ] GitHub repository created
- [ ] Code pushed to GitHub
- [ ] Lab 1 deployed to Streamlit Cloud
- [ ] Lab 2 deployed to Streamlit Cloud
- [ ] Public URLs added to READMEs

---

**Ready to deploy? Start with Step 1 above! 🚀**
