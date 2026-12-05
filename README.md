# Exploring Word Embeddings with GloVe

## Project Overview

This project explores pretrained GloVe (Global Vectors for Word Representation) embeddings using Python.

The goal is to understand how words are represented numerically and how mathematical techniques can be used to measure relationships between words and sentences.

## Dataset

This project uses pretrained GloVe 6B word embeddings with:

- Vocabulary: 50,000 words loaded
- Embedding dimensions: 50
- Training text: Wikipedia 2014 and Gigaword 5

The pretrained embedding file is not included in this repository because of its large size.

## Experiments

1. Loading and exploring pretrained GloVe embeddings.
2. Measuring word similarity using cosine similarity.
3. Finding nearest words in the embedding space.
4. Visualizing word embeddings using Principal Component Analysis (PCA).
5. Exploring word analogies through vector arithmetic.
6. Creating sentence representations using mean pooling.
7. Comparing sentence similarity and investigating limitations.

## Technologies

- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Jupyter Notebook

## Project Structure

```text
glove-word-embeddings-lab/
├── My_GloVe_Word_Embeddings_Project.ipynb
├── lab_utils.py
├── README.md
├── requirements.txt
├── .gitignore
└── results/
```

## Key Findings

- Words used in similar contexts can have similar vector representations.
- Cosine similarity measures the similarity between word vectors.
- PCA reduces embedding dimensions for visualization.
- Vector arithmetic can capture certain word relationships.
- Mean pooling creates sentence vectors but loses word order and struggles with negation.

## Limitations

GloVe produces static word embeddings, meaning each word has a fixed representation regardless of context.

Mean pooling also loses word order and some sentence-level meaning.

## Author

**Sabo Adamu Gidado**

Artificial Intelligence Undergraduate Student

GitHub: [ADAM91203](https://github.com/ADAM91203)
