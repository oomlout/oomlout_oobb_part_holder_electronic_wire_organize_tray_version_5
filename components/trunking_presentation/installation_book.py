"""Landscape A4 installation sheets. Diagrams are assembly maps, never drill templates."""
from pathlib import Path
import json

from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader, simpleSplit
from reportlab.lib.units import mm
from reportlab.pdfgen.canvas import Canvas

from .palette import SWATCHES
from working_trunking import fixing_centres
from components.instructions.assembly_offline import publish_offline_guide


def draw_map(pdf,p,txt):
    # Match the model origins and seams in the two Blender route builders.
    reach,length = p["reach"],p["length"]
    distance = reach+length
    narrow = p["narrow"]
    tee = 2*reach+length if narrow else 0
    scale = 300/(2*distance) if narrow else 387/(2*distance)
    if narrow:
        origin = (297-tee*scale/2,284)
    else:
        origin = (296,390)
    links,centres,ends = [],[],[]
    def loc(x,y):
        return (origin[0]+x*scale,origin[1]+y*scale)
    def line(a,b,colour):
        pdf.setStrokeColor(HexColor(SWATCHES[colour]))
        pdf.setLineWidth(scale*p["width"])
        pdf.line(*loc(*a),*loc(*b))
    def run(x,y,dx,dy,terminal=True,incoming=False):
        line((x,y),(x+length*dx,y+length*dy),"teal")
        links.append(loc(x,y))
        if p["zipped"]:
            stations = [length-n if incoming else n for n in (32.5,62.5)]
        else:
            stations = [n+length/2 for n in fixing_centres(length)]
            if terminal:
                links.append(loc(x+length*dx,y+length*dy))
                ends.append(loc(x+(length+6)*dx,y+(length+6)*dy))
        for n in stations:
            centres.append(loc(x+n*dx,y+n*dy))
    pdf.saveState()
    pdf.setLineCap(0)
    centres.append(loc(0,0))
    line((0,-reach),(0,0),"black")
    run(0,-reach,0,-1,incoming=True)
    if narrow:
        line((-p["width"]/2,0),(reach,0),"black")
        run(reach,0,1,0,False)
        line((tee-reach,0),(tee,0),"black")
        line((tee,-reach),(tee,reach),"black")
        links.append(loc(tee-reach,0))
        centres.append(loc(tee,0))
        for sign in (-1,1):
            run(tee,sign*reach,0,sign)
    else:
        line((-reach,0),(reach,0),"black")
        for sign in (-1,1):
            run(sign*reach,0,sign,0)
    for x,y in ends:
        pdf.setFillColor(HexColor(SWATCHES["black"]))
        pdf.circle(x,y,7,fill=1,stroke=0)
    for x,y in centres:
        pdf.setFillColor(HexColor("#FFFFFF"))
        pdf.setStrokeColor(HexColor("#163F40"))
        pdf.setLineWidth(1)
        pdf.circle(x,y,3.75,fill=1)
    for x,y in links:
        pdf.setFillColor(HexColor(SWATCHES["yellow"]))
        pdf.circle(x,y,6,fill=1,stroke=0)
    assert (len(links),len(centres))==(p["seams"],p["mounts"])
    pdf.restoreState()
    fx,fy=loc(0,-distance)
    txt(fx+36,fy-4,"FEED",10,True)
    txt(68,86,f'{len(links)} yellow joints    /    {len(centres)} white board holes',12,True)
    txt(68,68,"Orientation only. Mark the support through the printed floors.",10)


def joint_section(pdf,root,p,txt):
    """Cut both actual rails along the locking screw axis."""
    import trimesh
    mesh=trimesh.load_mesh(root/"parts"/p["kits"][0]["identity"]/"3dpr.stl")
    section=mesh.section(plane_origin=[0,0,0],plane_normal=[1,0,0])
    x0,y0,scale=293,213,13
    def x(y):
        return x0+y*scale
    def z(h):
        return y0+h*scale
    pdf.saveState()
    clip=pdf.beginPath()
    clip.rect(x(-17),z(-1),34*scale,13*scale)
    pdf.clipPath(clip,stroke=0)
    for offset,colour in [(-p["length"],"teal"),(0,"black")]:
        path=pdf.beginPath()
        for loop in section.discrete:
            path.moveTo(x(loop[0,1]+offset),z(loop[0,2]))
            for _,y,h in loop[1:]:
                path.lineTo(x(y+offset),z(h))
            path.close()
        pdf.setFillColor(HexColor(SWATCHES[colour]))
        pdf.drawPath(path,stroke=0,fill=1)
    pdf.restoreState()
    pdf.setFillColor(HexColor("#8F9DA5"))
    pdf.rect(x(4.5),z(1),3*scale,6.5*scale,stroke=0,fill=1)
    path=pdf.beginPath()
    path.moveTo(x(3),z(9))
    for y,h in [(9,9),(7.5,7.5),(4.5,7.5)]:
        path.lineTo(x(y),z(h))
    path.close()
    pdf.drawPath(path,stroke=0,fill=1)
    pdf.setFillColor(HexColor(SWATCHES["yellow"]))
    for y in [3.25,7.5]:
        pdf.rect(x(y),z(1.4),1.25*scale,2.4*scale,stroke=0,fill=1)
    pdf.setStrokeColor(HexColor("#46595B"))
    pdf.setLineWidth(1)
    pdf.line(x(-17),z(0),x(17),z(0))
    pdf.line(x(6),z(9.3),x(6),388)
    pdf.line(x(3.8),z(1.2),x(3.8),164)
    txt(75,402,"SECTION ALONG THE STRIP",11,True)
    txt(x(6),399,"M3 x 8 mm",13,True,center=True)
    txt(x(3.8),145,"Nut from below",13,True,center=True)
    txt(186,254,"Tongue",14,True,"#FFFFFF")
    txt(419,294,"Socket",14,True,"#FFFFFF")
    txt(70,91,"Screw tip clears the board by 1 mm in the model.",12,True)
    txt(70,71,"Printed profiles sectioned at the centre. Hardware shown schematically.",10)


def publish(root,out,p,url):
    shared=root/"components/instructions"
    style=json.loads((shared/"style.json").read_bytes())
    width,height=(x*mm for x in style["page_mm"])
    ink="#"+style["ink"]
    teal="#00676D"
    muted="#46595B"
    pdf=Canvas(str(out/"assembly_instructions.pdf"),pagesize=(width,height),invariant=1,pageCompression=1)
    pdf.setTitle(p["title"]+" | Installation")
    pdf.setAuthor("OOBB")
    slides=[]
    def text(x,y,value,size=12,bold=False,col=ink,center=False):
        pdf.setFont("Helvetica-Bold" if bold else "Helvetica",size)
        pdf.setFillColor(HexColor(col))
        (pdf.drawCentredString if center else pdf.drawString)(x,y,str(value))
    def wrap(x,y,value,span,size=13):
        for line in simpleSplit(value,"Helvetica",size,span):
            text(x,y,line,size)
            y-=size*1.35
        return y
    def rule(y):
        pdf.setStrokeColor(HexColor("#C8D5D6"))
        pdf.setLineWidth(.75)
        pdf.line(43,y,width-43,y)
    def link(x,y,title,href,span):
        text(x,y,title,12,True,teal)
        pdf.linkURL(href,(x,y-4,x+span,y+14),relative=0,thickness=0)
    def image(path,x,y,w,h):
        pdf.drawImage(ImageReader(str(path)),x,y,w,h,preserveAspectRatio=True,anchor="c",mask="auto")
    def view(suffix,x,y,w,h):
        image(root/"presentation"/(p["scene"]+suffix+".png"),x,y,w,h)
    def page(label,kind,step=0):
        n=len(slides)+1
        slides.append(dict(id=f"page-{n:02d}",number=n,label=label,kind=kind,steps=[step] if step else []))
        pad=style["margin_mm"]*mm
        pdf.setStrokeColor(HexColor("#"+style["border"]))
        pdf.setLineWidth(style["border_width_pt"])
        pdf.roundRect(pad,pad,width-2*pad,height-2*pad,style["border_radius_mm"]*mm)
        text(43,545,"OOBB    /    WIRE TRUNKING",11,True,teal)
        text(540,545,p["title"],11,True,muted)
        text(753,545,f"{n:02d} / 08",11,True)
        rule(532)
        text(43,491,(f"{step}. " if step else "")+label,26,True)
    page(p["title"],"cover")
    text(44,465,p["subtitle"],15,False,muted)
    view("-capped",44,80,752,370)
    link(44,48,"Open the project on GitHub",url+"/tree/main/installation/"+p["key"],210)
    text(462,48,"CAD illustrations. Print and check one joint before a full run.",11,False,muted)
    pdf.showPage()
    page("Print list","parts")
    text(44,461,"Use one complete single-copy project per set. The project and parts links open on GitHub.",13)
    for x,label in [(45,"BASE OR COVER"),(360,"SETS"),(455,"PIECES / SET"),(609,"FILES")]:
        text(x,422,label,10,True,teal)
    for i,kit in enumerate(p["kits"]):
        y=371-75*i
        folder=root/"parts"/kit["identity"]
        rule(y+37)
        image(folder/"part_1/3dpr.png",42,y-30,90,61)
        text(148,y,kit["label"],15,True)
        text(371,y,kit["count"],15,True)
        text(479,y,kit["pieces"],15)
        link(608,y,"3MF",url+"/raw/main/parts/"+kit["identity"]+"/working.3mf",36)
        link(682,y,"All pieces",url+"/tree/main/parts/"+kit["identity"],88)
    total=sum(k["count"]*k["pieces"] for k in p["kits"])
    spares=sum(r["spare"] for r in p["inventory"])
    rule(97)
    text(45,71,f"{total} printed pieces    /    {total-spares} installed    /    {spares} spare",14,True)
    text(45,46,"Keep this cover profile throughout the route." if p["zipped"] else
         "Keep the tee kit's extra pair of keys and screw joiner as spares. Match the channel width and depth.",12,False,muted)
    pdf.showPage()
    page("Hardware and supplies","details")
    text(44,459,"Counts include the support fixings shown. Choose the lengths for your own installation.",13)
    for i,item in enumerate(p["hardware"]):
        y=398-74*i
        rule(y+29)
        text(49,y,str(item["count"]),18,True,teal)
        text(98,y,item["name"],16,True)
        wrap(98,y-24,item["detail"],675,12)
    rule(128)
    text(44,101,"Before assembly",15,True)
    wrap(44,77,"Clean the printed recesses and test a joint. Verify the screw heads seat fully, the threads engage and the underside stays flat. Check that the fixings leave room for every lead.",730)
    pdf.showPage()
    for step,item in enumerate(p["steps"],1):
        page(item["title"],"instructions",step)
        if step==1:
            draw_map(pdf,p,text)
        elif step==2 and p["zipped"]:
            joint_section(pdf,root,p,text)
        else:
            suffix={2:"-exploded",3:"",4:"-capped"}[step]
            view(suffix,40,91,502,369)
            text(47,75,{2:"Keys and joiners shown apart for clarity.",3:"Check cable exits before clipping the lids down.",4:"Inspect each catch along the closed route."}[step],11,True)
        y=451
        for i,paragraph in enumerate(item["actions"]):
            text(565,y,chr(65+i),12,True,teal)
            y=wrap(586,y,paragraph,207,13)-25
        if y<16:
            raise ValueError(f"Long instructions on {p['key']} page {step}")
        pdf.showPage()
    page("Final checks","summary")
    view("-exploded",46,156,747,322)
    text(46,129,"Lifted covers and access points",14,True)
    wrap(46,104,"Check every seam from below before securing the assembly. Inspect the route from end to end. Release any trapped lead and check the covers can be removed for service.",743,12)
    text(46,47,"AI-generated CAD views. Routing is illustrative. Mechanical fit and retention require a physical check.",11,False,muted)
    pdf.showPage()
    pdf.save()
    target=publish_offline_guide(pdf=out/"assembly_instructions.pdf",slides=slides,
                                 title=p["title"]+" | OOBB installation",project_url=url+"/tree/main/installation/"+p["key"],
                                 template=shared/"assembly_viewer.html",step_count=4,attachments={"Parts CSV":out/"parts.csv"},dpi=110)
    target.write_bytes(target.read_bytes().replace(b"\r\n",b"\n"))
