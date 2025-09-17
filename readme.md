# Document Q&A with Hugging Face + LangChain

This Streamlit app allows you to upload a `.txt` or `.csv` document and ask questions about its content using Retrieval-Augmented Generation (RAG) with Hugging Face models and LangChain.

## Features

- **Document Upload:** Supports `.txt` and `.csv` files.
- **Text Chunking:** Splits documents into manageable chunks for processing.
- **Embeddings:** Uses `sentence-transformers/all-MiniLM-L6-v2` for semantic search.
- **Vector Store:** Stores document embeddings using FAISS for efficient retrieval.
- **LLM Integration:** Uses Hugging Face's GPT-2 model for answer generation.
- **Retrieval QA:** Combines retrieval and generation to answer user queries based on the uploaded document.
- **Streamlit UI:** Simple web interface for uploading documents and asking questions.

## Requirements

- Python 3.8+
- [Streamlit](https://streamlit.io/)
- [transformers](https://huggingface.co/docs/transformers/index)
- [torch](https://pytorch.org/)
- [langchain](https://python.langchain.com/)
- [faiss-cpu](https://github.com/facebookresearch/faiss)
- [sentence-transformers](https://www.sbert.net/)

## Installation

```bash
pip install streamlit transformers torch langchain faiss-cpu sentence-transformers
```

## Usage

1. **Run the app:**
   ```bash
   streamlit run app_rag.py
   ```

2. **Upload a document:**  
   Use the file uploader to select a `.txt` or `.csv` file.

3. **Ask a question:**  
   Enter your question in the text input box.

4. **View the answer:**  
   The app will display an answer based on the content of your uploaded document.

## Notes

- The app uses GPT-2 by default for local compatibility. Larger models (like Falcon-7B) require more resources and may not run on typical PCs.
- If you encounter SSL errors, the app disables SSL verification for Hugging Face downloads by default.
- For best results, use concise questions and reasonably sized documents.

## Example

![screenshot](screenshot.png)

## License

This project is for educational purposes.