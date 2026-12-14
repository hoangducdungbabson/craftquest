"""Workshop planning rules, presentation and printable lesson."""
from decimal import Decimal, ROUND_HALF_UP
from html import escape
from io import BytesIO
from textwrap import shorten
from fpdf import FPDF

D = Decimal
levels = ["Beginner", "Practiced", "Advanced"]
regions = ["Anywhere", "Asia", "Europe", "Africa", "Americas"]
stages = ["Welcome", "Observe", "Demonstrate", "Make", "Share", "Tidy"]


def money(x):
    return f"${D(str(x)).quantize(D('.01'),rounding=ROUND_HALF_UP):,.2f}"


def timeline(minutes):
    parts = [minutes//10, minutes//8, minutes//8, 0, minutes//10, max(2,minutes//16)]
    parts[3] = minutes - sum(parts)
    return dict(zip(stages,parts))


def region(origin):
    label = origin.lower().replace('possibly ','').replace('probably ','')
    for area, prefixes in [
        ('Asia',('viet','chin','japan','korea','iran','india','syria','pakistan','thailand','indonesia')),
        ('Africa',('egypt','coptic','morocco','tunisia')),
        ('Europe',('british','french','italian','dutch','spanish','swiss','german','flemish','austrian','european','greek','south netherlandish','montenegrin','continental european')),
        ('Americas',('american','maya','peruvian','moche','nasca','chimú','wari','paracas','ancestral puebloan','nayarit'))]:
        if label.startswith(prefixes):
            return area
    return "Unassigned"


def total_for(lines, n, fixed):
    total = fixed
    for item, unit, units, share, price in lines:
        total += ((n+share-1)//share)*units*price
    return total


def capacity(lines, budget, fixed):
    # Largest affordable whole group within the slider range.
    low, high = 0, 500
    while low < high:
        mid = (low+high+1)//2
        if total_for(lines,mid,fixed) <= budget:
            low = mid
        else:
            high = mid-1
    return low


def rank_choices(options, level, budget):
    def sort_key(name):
        cost, difficulty, minimum = options[name]
        gap = abs(difficulty-levels.index(level))
        return (cost > budget, max(D(0),cost-budget), gap, -minimum, cost, name)
    return sorted(options,key=sort_key)


def hero():
    # A repeating quilt of four-petal rosettes, checkerboards and arches.
    colors = ['#eaa635','#f7e6bf','#aa4227','#3e7162','#f5b69b','#262e52']
    tiles = ''
    for i in range(12):
        bg = colors[[2,1,3,0,5,4,0,1,4,3,2,5][i]]
        ink = colors[[1,5,4,2,0,2,5,3,5,1,0,4][i]]
        if i in [0,3,5,8,10]:
            shape = ('<i style="background:'+ink+';border-radius:100% 0"></i><i style="background:'+ink+';border-radius:0 100%"></i>') 
            shape += shape.replace('100% 0','XX').replace('0 100%','100% 0').replace('XX','0 100%')
        elif i in [1,6,9]:
            shape = '<i style="grid-area:1/1/3/3;background:repeating-conic-gradient('+ink+' 0 25%,transparent 0 50%) 0/50% 50%"></i>'
        else:
            shape = '<i style="grid-area:1/1/3/3;border-radius:100% 100% 0 0;background:radial-gradient(circle at bottom,'+bg+' 20%,'+ink+' 21% 36%,'+bg+' 37% 51%,'+ink+' 52%)"></i>'
        tiles += f'<span style="aspect-ratio:1;display:grid;grid-template:1fr 1fr/1fr 1fr;background:{bg}">{shape}</span>'
    return f"""<div style="display:flex;flex-wrap:wrap;align-items:stretch;background:#193f38;color:#fff1d6;border-radius:18px;overflow:hidden">
    <div style="padding:clamp(20px,4vw,40px);flex:2 1 300px;align-self:center">
    <div style="font:700 11px sans-serif;letter-spacing:3px;color:#ffca82">CRAFTQUEST　 /　 STUDIO 02</div>
    <div style="font:clamp(32px,5vw,56px)/1.03 Georgia;margin:20px 0">From museum<br>to <em style="color:#ffc6a3">workshop.</em></div>
    <div style="font:15px/1.55 sans-serif">Find an object. Price the materials.<br>Take a lesson plan into the classroom.</div></div>
    <div aria-hidden="true" style="flex:1 1 260px;display:grid;grid-template-columns:repeat(4,1fr);align-content:center;background:#193f38">{tiles}</div></div>"""


def heading(number, title):
    return f'<div style="margin:18px 0 8px;border-top:1px solid #c89a72;padding-top:16px;font:29px Georgia"><span style="font:600 13px sans-serif;color:#c76640;letter-spacing:2px">{number}　</span>{escape(title)}</div>'


def cards(items):
    out = '<div style="display:flex;gap:8px;flex-wrap:wrap">'
    for label, value in items:
        out += f'<div style="flex:1 1 130px;background:#f7eedf;color:#183c34;border-radius:10px;padding:15px"><small>{escape(label)}</small><div style="font:24px Georgia;overflow-wrap:anywhere">{escape(value)}</div></div>'
    return out+'</div>'


def proposal(obj, photo, name, brief, schedule, steps, lines, budget, fixed, total, notes):
    pdf = FPDF()
    pdf.set_auto_page_break(False)
    pdf.set_margins(17,15,17)
    def text(s):
        return str(s).replace('–','-').replace('’',"'").replace('•','/').encode('latin1','replace').decode('latin1')
    def line(s,size=11,bold=False,space=6):
        pdf.set_font('Helvetica','B' if bold else '',size)
        pdf.multi_cell(176,space,text(s),new_x="LMARGIN",new_y="NEXT")
    def label(s):
        pdf.ln(4)
        pdf.set_text_color(161,66,37)
        line(s.upper(),10,True)
        pdf.set_text_color(29,58,52)
    def page(i,title):
        pdf.add_page()
        pdf.set_fill_color(248,242,230)
        pdf.rect(0,0,210,297,'F')
        pdf.set_fill_color(23,61,54)
        pdf.rect(0,0,210,44,'F')
        pdf.set_text_color(249,210,149)
        line('CRAFTQUEST    /    TEACHING STUDIO                                          WORKSHOP     0'+str(i)+'   /   02',10,True)
        pdf.set_text_color(255,248,225)
        pdf.set_font('Times','B',24)
        pdf.cell(175,15,text(title))
        pdf.set_xy(17,49)
        pdf.set_text_color(29,58,52)
        line(brief,11,True)
        pdf.set_xy(17,278)
        line('CraftQuest     /     The Metropolitan Museum of Art, Open Access     /     Object '+str(obj[0]),9)
        pdf.set_xy(17,58)
    page(1,name)
    if photo:
        try:
            pdf.image(BytesIO(photo),17,62,65,59,keep_aspect_ratio=True)
        except (ValueError,OSError):
            pass
    pdf.set_xy(87 if photo else 17,65)
    pdf.set_font("Times","B",16)
    pdf.multi_cell(105,7,text(shorten(obj[1].split('|')[-1],width=66)),new_x="LEFT",new_y="NEXT")
    pdf.set_font("Helvetica","",10)
    pdf.multi_cell(105,5,text(shorten(' / '.join(obj[2:5]),width=126)))
    pdf.set_xy(17,123)
    pdf.set_font('Helvetica','U',10)
    pdf.cell(170,6,obj[5],link=obj[5])
    pdf.set_xy(17,132)
    label("Learning goal")
    line("Identify a design decision in the object and adapt it in a new piece. Explain one change using visual evidence.")
    label("Look together")
    line("What detail first caught your eye? Trace its outline in the air. Use the museum record to distinguish what you see from what you infer.")
    label("Demonstrate and make")
    line(steps)
    line(notes)
    label("Share")
    line("Show a partner the detail you borrowed. Where did your own idea take over?")
    label("Budget check   /   USD")
    line("Budget "+money(budget)+"      Estimate "+money(total)+"      Balance "+money(budget-total),12,True)
    page(2,"Facilitator sheet")
    label("Run of show   /   elapsed minutes")
    start = 0
    for stage, duration in schedule.items():
        line(f"{start:03} - {start+duration:03}      {stage}    ({duration} min)",11,False,8)
        start += duration
    label("Materials   /   whole units")
    for item, unit, qty, price in lines:
        line(f"[   ]   {item}   /   {qty} x {unit} at {money(price)}   =   {money(price*qty)}",11,False,9)
    label("Cost summary")
    line("Materials  "+money(total-fixed)+"      Fixed costs  "+money(fixed))
    line("Total  "+money(total)+"      Budget  "+money(budget)+"      Balance  "+money(budget-total),12,True)
    line("Within budget" if total<=budget else "Over budget - revise before booking.",11,True)
    label("Planning notes")
    line("Prices are editable estimates. Confirm quantities and prices with your supplier. Include any teaching fees, venue, taxes and other overhead in fixed costs.")
    line("Use the linked museum record for full object text and images. Activity design and timing are CraftQuest suggestions.")
    return bytes(pdf.output())
