from ai.briefly_ai.rag.chunker import chunk_document
from ai.briefly_ai.rag.retriever import rrf_fuse
def test_chunker_creates_stable_ids():
    items=chunk_document("word "*900)
    assert len(items)>=2 and items[0].chunk_id
def test_rrf_fuses_two_rankings():
    fused=rrf_fuse([{"id":"a"}],[{"id":"a"},{"id":"b"}])
    assert fused[0]["item"]["id"]=="a"
