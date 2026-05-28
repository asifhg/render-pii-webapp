from presidio_analyzer import AnalyzerEngine

analyzer = AnalyzerEngine()

def extract_pii(text):
    results = analyzer.analyze(text=text, language="en")

    output = []
    for r in results:
        output.append({
            "entity_type": r.entity_type,
            "text": text[r.start:r.end],
            "start": r.start,
            "end": r.end,
            "score": r.score
        })

    return output
