"""rows(tables): what each page number counts, for the table page_numbers. A page is written as the reader gave it ("img 3", "p. 264", "p. 12 del PDF"), and in one newspaper "4" may be the
fourth page of the file or the page printed on the paper. This says which, as far as the words of the page or the name of the file show. build.py runs it. Nobody enters it, and no page is changed."""
import re
NUMBER=re.compile(r'\d+')
STATED=[('file',re.compile(r'\bpdf\b',re.I)),('issue',re.compile(r'\bof the issue\b|\bdel número\b',re.I)),
 ('image',re.compile(r'(?:im|imgs?|imag|imágenes|imagen|images?)\b\.?\s*\d',re.I)),('leaf',re.compile(r'(?:ff?|fols?|folios?)\b\.?\s*\d',re.I)),
 ('entry',re.compile(r'(?:ficha|catalogue entry)\b',re.I)),('printed',re.compile(r'(?:book|journal) pp?\.\s*\d',re.I)),('page',re.compile(r'(?:(?:pp?|págs?|pages?)\b\.?\s*)?\d',re.I))]
# The files of the old Gaceta are named with the printed pages that they hold: A00920-00923.pdf
IN_PDF=re.compile(r'(\d+)(?:\s*(?:-|ó|y|and|,)\s*\d+)*\s*(?:del|of the|en el)\s+pdf\b',re.I)   # "fol. 15; article, p. 12 of the PDF": 12
SPAN=re.compile(r'^https?://www\.boe\.es/.*/[A-Z](\d{5})-(\d{5})\.pdf$')
def of(page,url=None):
    """-> {counts, how, printed, in_file}. printed, in_file: of the first page, if the text names several"""
    p=page.strip(); kind=next((k for k,r in STATED if (r.search(p) if k in('file','issue') else r.match(p))),'other'); how='words' if kind not in('page','other') else None
    N=[int(x) for x in NUMBER.findall(p)] if kind in('page','printed') else [int(x) for x in IN_PDF.findall(p)] if kind=='file' else []; m=SPAN.match(url or ''); printed=in_file=None
    if kind=='file' and N: in_file=N[0]
    if kind=='printed' and N: printed=N[0]
    if m and N:
        a,b=int(m[1]),int(m[2]); long=b-a+1
        if kind=='page' and re.fullmatch(r'(?:pp?\.\s*)?\d+(?:\s*(?:-|ó|y|,)\s*\d+)*',p):   # nothing else is written there that could be taken for a page
            on_paper=all(a<=x<=b for x in N); by_order=all(1<=x<=long for x in N)
            if on_paper and (a==1 or not by_order): kind,how,printed,in_file='printed','file_name',N[0],N[0]-a+1
            elif by_order and not on_paper: kind,how,printed,in_file='file','file_name',a+N[0]-1,N[0]
        elif kind=='file' and 1<=in_file<=long: printed=a+in_file-1
    return dict(counts=kind,how=how,printed=printed,in_file=in_file)
def rows(tables):
    """tables: {name: rows}. One row for each page of each document that any of them names"""
    url={s['id']:s.get('url') for s in tables['sources']}; seen=sorted({(r['source_id'],str(r['page'])) for t,L in tables.items() for r in L if isinstance(r,dict) and r.get('source_id') in url and str(r.get('page') or '').strip()})
    return [dict(source_id=s,page=p,**of(p,url[s])) for s,p in seen]
