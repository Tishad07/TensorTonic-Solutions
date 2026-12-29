# Author : Tishad07

def text_chunking(tokens: list, chunk_size: int, overlap: int) -> list:
    """
    Returns fixed-size token chunks with the requested overlap.
    """

    i =0
    step = abs(chunk_size - overlap)
    ans = []
    y = len(tokens)
    
    while i < y :
        chunks = tokens[i:i + chunk_size]
        ans.append(chunks)

        if i + chunk_size >= y:
            break

        i += step

    return ans
