# 4: Retrieval System

## Objective

Retrieve relevant fashion products using semantic similarity search.

## Approach

* Generated query embeddings using CLIP.
* Stored multimodal product embeddings in ChromaDB.
* Performed vector similarity search to find the top matching products.

## Outcome

* Successfully indexed 68 products in ChromaDB.
* Retrieved relevant fashion products based on user queries.
* Established the retrieval layer for downstream recommendation modules.

## Key Learning

Vector databases enable semantic search, allowing product retrieval based on meaning rather than exact keyword matching.
