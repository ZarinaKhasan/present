import sys
sys.stdout = open(sys.stdout.fileno(), mode='w', encoding='utf8', buffering=1)

from pdfminer.pdfparser import PDFParser
from pdfminer.pdfdocument import PDFDocument
from pdfminer.pdfpage import PDFPage
from pdfminer.pdfinterp import PDFResourceManager, PDFPageInterpreter
from pdfminer.converter import PDFPageAggregator
from pdfminer.layout import LAParams, LTTextBox, LTChar, LTAnno, LTFigure, LTRect, LTLine
from pdfminer.pdfdevice import PDFDevice

rsrcmgr = PDFResourceManager()
laparams = LAParams(detect_vertical=True, all_texts=True)
device = PDFPageAggregator(rsrcmgr, laparams=laparams)
interpreter = PDFPageInterpreter(rsrcmgr, device)

with open(r'C:\Users\Зарина\Desktop\Презентация БМЭ\самопрезентация [Автосохраненный].pdf', 'rb') as f:
    for page_num, page in enumerate(PDFPage.get_pages(f)):
        interpreter.process_page(page)
        layout = device.get_result()
        print(f'=== PAGE {page_num+1} ===')
        print(f'  width: {layout.width:.0f}, height: {layout.height:.0f}')

        def explore(obj, depth=0):
            prefix = '  ' * depth
            bbox_str = ''
            if hasattr(obj, 'bbox'):
                x0,y0,x1,y1 = obj.bbox
                bbox_str = f'({x0:.0f},{y0:.0f},{x1:.0f},{y1:.0f})'

            if isinstance(obj, LTRect):
                print(f'{prefix}[RECT] {bbox_str}')

            elif isinstance(obj, LTChar):
                text = obj.get_text()
                print(f'{prefix}[CHAR] {text!r} font={obj.fontname} size={obj.size:.1f} {bbox_str}')

            elif isinstance(obj, LTAnno):
                text = obj.get_text()
                if text.strip():
                    print(f'{prefix}[ANNO] {text!r}')

            elif isinstance(obj, LTTextBox):
                text = obj.get_text().strip()[:50]
                print(f'{prefix}[TEXTBOX] {bbox_str} {text!r}')
                for child in obj:
                    explore(child, depth+1)

            elif isinstance(obj, LTFigure):
                print(f'{prefix}[FIGURE] {bbox_str}')
                for child in obj:
                    explore(child, depth+1)
            else:
                print(f'{prefix}[{type(obj).__name__}] {bbox_str}')

        explore(layout)
        print()
