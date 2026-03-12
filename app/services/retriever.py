def split_text(text: str, chunk_size: int = 200, overlap: int = 50):
    text = text.replace("\r\n", "\n").replace("\r", "\n").strip()

    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def retrieve_relevant_chunks(question: str, chunks: list[str], top_k: int = 2):
    question_lower = question.lower()
    scored_chunks = []

    for chunk in chunks:
        chunk_lower = chunk.lower()
        score = 0

        for ch in question_lower:
            if ch.strip() and ch in chunk_lower:
                score += 1

        scored_chunks.append((score, chunk))

    scored_chunks.sort(key=lambda x: x[0], reverse=True)

    result = [chunk for score, chunk in scored_chunks[:top_k] if score > 0]
    return result