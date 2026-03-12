from textExtraction import extract_text_from_pdf
from textExtraction import extract_text_with_fitz
from normalize import group_calls
from parsing import parse_calls
from clustering import classify
from openai import classify_llm
from matchAlgorithm import match_calls
from endopoint import get_data, app

PDF_PATH = "./file.pdf"

def main():

    print("Extrayendo texto del PDF...")
    lines = extract_text_from_pdf(PDF_PATH)
    print("Lineas encontradas: ", len(lines), lines)
    
    #if not lines:
    #    lines = extract_text_with_fitz(PDF_PATH)
#
    ##print("Lineas encontradas: ", len(lines), lines)
#
    #print("Agrupando convocatorias...")
    #grouped_calls = group_calls(lines)
    ##print(f"grouped_calls: ", group_calls)
#
    #print("Convocatorias detectadas:", len(grouped_calls))
#
    #calls = []
#
    #print("Parseando convocatorias...")
    #for call_text in grouped_calls:
    #    data = parse_calls(call_text)
    #    calls.append(data)
    ##print(f"calls: ", calls)
#
    #print("Clasificando convocatorias...")
    #classify_calls = classify(calls)
    #for call in classify_calls:
    #    print(call["category"], "\n")
#
    ##print("Clasificación con IA...")
    ##ai_calls = classify_llm(calls)
    ##print(f"ai_calls: ", ai_calls)
#
    #business = {
    #    "name": "MiEmpresa",
    #    "sector": "innovacion"
    #}
#
    #print("Aplicando matching...")
    #matches = match_calls(classify_calls, business)
    #print(f"Convocatorias que matchean: ", len(matches))
#
    #print("Cargando datos en la API...")
    #get_data(matches)
#
    #print("Arrancando servidor...")
    #app.run(debug=True)


if __name__ == "__main__":
    main()