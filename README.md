# NLP Laboratory Materials — Start Here

Four labs · each lab has 4 × 45-minute periods (180 minutes) · 720 minutes in total · English · CPU only

## What you submit
Submit **one combined experiment report** after all four labs. Use Report_Template.md (or copy the matching HTML template into your document editor). Insert the requested tables and figures; short answers are enough. Include your actual LLM prompts and raw replies in the appendix. Export one PDF if your instructor has not specified another report format.

You do not need to write a long theory review. Each notebook states exactly what belongs in the report using IDs such as L1-R1 and L4-Q2. Save your notebooks and results as working records.

## Files to open, in order
1. Lab_01_GloVe.ipynb — word similarities, a word map, and sentence vectors.
2. Lab_02_Attention_Transformer.ipynb — attention calculations, masking, and an encoder.
3. Lab_03_Linguistic_Analysis.ipynb — POS, dependencies, and NER comparison.
4. Lab_04_Sentiment_Comparison.ipynb — traditional model, MLP, and your chosen LLM.

The matching HTML files in handouts/ are read-only guides. Run the IPYNB notebooks to do the experiments. Keep lab_utils.py, data/ and the notebooks together.

## Before the first class: download GloVe
Download **glove.6B.50d.txt** (about 171 MB):
- File page: https://huggingface.co/JeremiahZ/glove/blob/main/glove.6B.50d.txt
- Direct download: https://huggingface.co/JeremiahZ/glove/resolve/main/glove.6B.50d.txt?download=true

On the file page, click **Download file**. Saving the page itself does not download the vectors. Put the actual text file in **data/**. Keep the exact filename. It is not included in the small class ZIP.

GloVe and Word2Vec are different methods for learning static word embeddings. This package uses pre-trained **GloVe**, without training embeddings. It loads only a subset into memory for the exercises. The original GloVe project and license are at https://nlp.stanford.edu/projects/glove/.

## One-time setup
Use **Python 3.12, 64-bit**. Internet is needed for setup and downloading GloVe. Labs 1–3 and the two local models in Lab 4 run offline after setup. The LLM activity uses an online model of your choice.

Open a terminal in this extracted folder. On **Windows**, run these commands one at a time:

~~~text
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m notebook
~~~

On **macOS/Linux**:

~~~text
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m notebook
~~~

The requirements include a small English spaCy model for Lab 3. A teacher can complete setup on classroom computers before class. GPU software and PyTorch are not required. The complete downloaded environment is larger than the small class ZIP.

## Lab 3 setup
The one-time requirements installation above also installs spaCy and en_core_web_sm. If either is missing, rerun that same installation command, then restart the notebook kernel.

## How to run a notebook
1. In the Jupyter browser window, open the first notebook.
2. Click the first cell, then press **Shift + Enter**. Continue from top to bottom.
3. Read the label before each task:
   - **Run this cell** — run the supplied code.
   - **Change this value** — edit only the named values, then run.
   - **Record your result** — put the specified result in the report.
   - **Answer the question** — write a short answer in the report.
4. When you change an input, rerun its cell and the cells that use that result. Use **Restart Kernel and Run All Cells** if the state becomes confusing.
5. Figures and tables are saved automatically in **results/**. Later runs can replace earlier files. Copy a figure/table to your report or give it another name before trying another setting.
6. Save the notebook after your work. You can also write notes in the question cells, but the final submission is still one combined report.

All notebooks run with the supplied example values. Lab 4 deliberately leaves actual LLM replies empty; these remain **pending** until you paste your real replies. Never invent a model reply or score.

## Before Lab 4
Choose one accessible LLM website. No API code, payment or local LLM download is required by the exercise. Record the model name, date, website and settings if shown. Use fresh conversations for the two prompts. Finalize your prompts on practice examples before testing the common C01–C20 reviews.

## Troubleshooting
- **No module named ...:** install requirements using the same environment that launches Jupyter; then restart the kernel.
- **GloVe file not found:** put the downloaded TXT file in data/. Do not use the HTML page as a TXT file.
- **spaCy model not found:** rerun installation of requirements.txt, then restart the kernel. Ask your teacher if GitHub downloads are unavailable.
- **MLP convergence warning:** record it and inspect the loss curve. It does not mean that the whole notebook failed.
- **LLM reply invalid/pending:** keep all C01–C20 IDs and use only positive/negative. Record any formatting follow-up prompt; do not provide gold answers.

## Data and interpretation
The sentiment and NER sentences are authored/synthetic teaching examples; see data/README.md. Scores on these small datasets do not establish real-world model superiority. Attention weights in Lab 2 use small illustrative inputs and untrained parameters; they are not evidence of a trained model's language understanding.

## AI help
Record any additional AI help in the report. In the LLM activity, prompts and real replies are part of the required evidence. Explain your own results in your own words.
