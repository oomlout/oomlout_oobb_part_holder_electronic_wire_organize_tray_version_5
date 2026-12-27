"""One-page contact sheet and dimensional agreement for the strip."""
from pathlib import Path
import fitz

from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
import trimesh

from working_zip_tie import layout
from working_zip_tie_render import render_strip, strap

ROOT = Path(__file__).resolve().parent
INK, GREY, TEAL = "#203236", "#405459", "#007B81"
PAPER = "#F6F4EF"


def label(c,x,y,text,size=11,colour=INK,bold=False,align="left"):
    c.setFillColor(HexColor(colour))
    c.setFont("Helvetica-Bold" if bold else "Helvetica",size)
    draw = {"left": c.drawString,"center": c.drawCentredString,"right": c.drawRightString}
    draw[align](x,y,text)


def line(c,x1,y1,x2,y2,colour=TEAL,weight=0.8):
    c.setStrokeColor(HexColor(colour))
    c.setLineWidth(weight)
    c.line(x1,y1,x2,y2)


def span(c,x1,x2,y,text):
    line(c,x1,y,x2,y)
    for x in (x1,x2):
        line(c,x,y-3,x,y+3)
    label(c,(x1+x2)/2,y+5,text,10,TEAL,True,"center")


def tie_section(folder,p,**kwargs):
    """Transverse cut through a real inlet or run passage and the rendered band."""
    scale = kwargs.get("section_scale",16)
    radius = kwargs.get("cable_radius_mm",3)
    base = 100
    target = folder/"tie_section.pdf"
    c = Canvas(str(target),pagesize=(900,470),invariant=1)
    c.setAuthor("OOBB")
    c.setTitle("Recessed zip-tie seat")
    label(c,36,425,"Recessed zip-tie seat",26,INK,True)
    label(c,864,426,f"Section through a {p.passage_width_mm:g} mm passage",12,GREY,False,"right")
    line(c,36,405,864,405)

    def profile(section,axes,fill):
        path = c.beginPath()
        for loop in section.discrete:
            for i,(x,z) in enumerate(loop[:,axes]):
                draw = path.lineTo if i else path.moveTo
                draw(450+x*scale,base+z*scale)
            path.close()
        c.setFillColor(HexColor(fill))
        c.setStrokeColor(HexColor(INK))
        c.setLineWidth(.7)
        c.drawPath(path,stroke=1,fill=1,fillMode=0)

    mesh = trimesh.load_mesh(folder/"3dpr.stl")
    profile(mesh.section([0,1,0],[0,p.first_passage_mm,0]),[0,2],"#00B1B7")
    for i,colour in enumerate(("#314349","#B22F21","#314349")):
        c.setFillColor(HexColor(colour))
        c.circle(450+(i-1)*2*radius*scale,base+(p.depth+radius)*scale,radius*scale,stroke=0,fill=1)
    profile(strap(p,cable_radius_mm=radius).section([1,0,0],[0,0,0]),[1,2],"#FEC601")
    left,right = 450-p.w*scale/2,450+p.w*scale/2
    c.setDash(4,3)
    for x in (left,right):
        line(c,x,73,x,base+scale*(p.depth+4),GREY)
    c.setDash()
    span(c,left,right,66,f"{p.w:g} mm outside width")
    line(c,left-36,base,right+36,base,GREY,1.4)
    label(c,36,base-4,"Mounting surface",12,GREY)
    label(c,450,base+scale*6-4,f"{2*p.tie_half_width:g} mm bridge",13,INK,True,"center")
    label(c,36,314,f"{p.tie_width_mm:g} × {p.tie_thickness_mm:g} mm tie",14,INK,True)
    label(c,36,295,"Band shown without buckle",11,GREY)
    line(c,36,283,211,283)
    line(c,211,283,278,267)
    label(c,36,198,f"{p.side_recess:g} mm recess",14,INK,True)
    label(c,36,178,"On both sides",11,GREY)
    line(c,131,189,left+p.side_recess*scale,189,INK)
    label(c,865,295,f"{p.tie_side_clearance_mm:g} mm inset",14,INK,True,"right")
    label(c,865,275,"From the outer face",11,GREY,False,"right")
    line(c,864,264,730,264)
    line(c,730,264,right-p.tie_side_clearance_mm*scale,196)
    label(c,865,161,f"R{p.tie_bend_radius_mm:g} mm",14,INK,True,"right")
    label(c,865,141,"Upper and lower turns",11,GREY,False,"right")
    line(c,865,130,718,130)
    line(c,718,130,652,160,INK)
    label(c,36,22,"AI-generated CAD section. Nominal dimensions, before printing.",9,GREY)
    c.save()
    with fitz.open(target) as doc:
        doc[0].get_pixmap(dpi=128).save(folder/"tie_section.png")


def plan(c,folder,p,x,back):
    # The orthographic camera centres the entire STL, including the tongue.
    scale = 348/(p.l+p.tongue_reach_mm)
    side = 348*1.055
    y = 450
    name = "underside" if back else "top"
    c.saveState()
    clip = c.beginPath()
    clip.rect(x-4,y-69,356,138)
    c.clipPath(clip,stroke=0)
    c.drawImage(str(folder/(name+".png")),x+(348-side)/2,y-side/2,side,side,mask="auto")
    c.restoreState()
    if p.l>100:
        if back:
            span(c,x,x+scale*p.l,518,f"{len(p.passages)} tie passages at {p.station_pitch_mm:g} pitch")
            label(c,x+174,380,f"{p.passage_width_mm:g} × {p.passage_height_mm:g} clear     ·     Nut underneath the tongue",10,TEAL,True,"center")
        else:
            span(c,x,x+scale*p.l,518,f"{p.l:g} installed")
            label(c,x+174,380,f"Lock at {p.lock_center_mm:g}     ·     {len(p.mounts)} board holes at {p.station_pitch_mm:g} pitch",10,TEAL,True,"center")
        return
    if back:
        a,b = p.passages
        span(c,x+scale*a,x+scale*b,521,f"{b-a:g} pitch")
        for station, text in ((0,"Socket"),(p.l+p.lock_center_mm,"Nut pocket")):
            dx = x+scale*(station or p.lock_center_mm)
            line(c,dx,y-16,dx,380)
            label(c,dx,367,text,10,TEAL,True,"center")
        label(c,x+174,367,f"{p.passage_width_mm:g} × {p.passage_height_mm:g} clear",10,TEAL,True,"center")
    else:
        seam = x+scale*p.l
        span(c,x,seam,521,f"{p.l:g} installed")
        span(c,seam,x+348,521,f"{p.tongue_reach_mm:g}")
        a,b = p.mounts
        span(c,x+a*scale,x+b*scale,367,f"{b-a:g} pitch")
        for station in (a,b,p.lock_center_mm):
            dx = x+scale*station
            line(c,dx,y-18,dx,381 if station == p.lock_center_mm else 367)
        label(c,x+p.lock_center_mm*scale,367,"Lock",10,TEAL,True,"center")
        line(c,x-11,y-60,x-11,y+60)
        for dy in (-60,60):
            line(c,x-14,y+dy,x-8,y+dy)
        c.saveState()
        c.translate(x-17,y)
        c.rotate(90)
        label(c,0,0,f"{p.w:g} wide",10,TEAL,True,"center")
        c.restoreState()


def joint(c,folder,p):
    # Cut both exported meshes down the screw centreline. Only the added hardware
    # is schematic. The shoulders are visible in the underside plan.
    section = trimesh.load_mesh(folder/"3dpr.stl").section([1,0,0],[0,0,0])
    scale, base, seam = 14, 129, 557
    def xy(y,z):
        return seam+y*scale, base+z*scale
    def profile(points,colour):
        path = c.beginPath()
        path.moveTo(*xy(*points[0]))
        for point in points[1:]:
            path.lineTo(*xy(*point))
        path.close()
        c.setFillColor(HexColor(colour))
        c.setStrokeColor(HexColor(INK))
        c.setLineWidth(0.5)
        c.drawPath(path,stroke=1,fill=1)
    c.saveState()
    clip = c.beginPath()
    clip.rect(470,base-1,386,p.depth*scale+2)
    c.clipPath(clip,stroke=0)
    for shift,colour in ((-p.l,"#24ABB1"),(0,"#A9E1DF")):
        for ring in section.discrete:
            profile([(y+shift,z) for x,y,z in ring],colour)
    a,z = p.lock_center_mm, p.depth
    bottom = z-p.lock_length_mm
    profile([(a-3,z),(a+3,z),(a+3,z-.15),(a+1.5,z-1.65),(a+1.5,bottom),
             (a-1.5,bottom),(a-1.5,z-1.65),(a-3,z-.15)],"#4F6066")
    for sign in (-1,1):
        inner, outer = a+1.5*sign,a+2.75*sign
        high,low = p.nut_seat_mm,p.nut_seat_mm-p.nut_thickness_mm
        profile([(inner,low),(outer,low),(outer,high),(inner,high)],"#FEC601")
    c.restoreState()
    line(c,470,base-1,856,base-1,GREY)
    label(c,475,265,"First strip",10,TEAL,True)
    label(c,851,265,"Next strip",10,TEAL,True,"right")
    label(c,641,265,"M3 × 8",10,INK,True,"center")
    label(c,483,110,"Board",10,GREY)
    label(c,641,110,"M3 hex nut",10,INK,True,"center")
    line(c,610,153,593,119,INK)
    label(c,853,110,f"{bottom:g} mm if head is flush",10,TEAL,True,"right")


def save_sheet(c,folder,**kwargs):
    resolution = kwargs.get("resolution",160)
    c.save()
    target = folder / "contact_sheet"
    with fitz.open(target.with_suffix(".pdf")) as doc:
        doc[0].get_pixmap(dpi=resolution).save(target.with_suffix(".png"))


def branch_sheet(folder,p,title,**kwargs):
    c = Canvas(str(folder/"contact_sheet.pdf"),pagesize=(900,675),invariant=1)
    c.setTitle(title)
    c.setAuthor("OOBB")
    c.setFillColor(HexColor(PAPER))
    c.rect(42,90,442,345,fill=1,stroke=0)
    label(c,42,620,p.printed_pieces[0]["name"],28,INK,True)
    label(c,858,621,f"Prototype {p.revision}    /    Dimensions in mm",11,GREY,False,"right")
    mesh = trimesh.load_mesh(folder/"3dpr.stl")
    sizes = " × ".join(f"{v:g}" for v in mesh.extents)
    label(c,42,595,f"{p.w:g} wide at each seam    ·    {p.hub:g} from hub to seam    ·    Print envelope {sizes}",13,GREY)
    line(c,42,580,858,580,TEAL,1.2)
    for x,name,caption in ((550,"top","Top"),(550,"underside","Underside")):
        y = 310 if name=="top" else 68
        label(c,x,y+225,caption,14,INK,True)
        c.drawImage(str(folder/(name+".png")),x+30,y,218,218,mask="auto")
    label(c,42,548,"Cable route",16,INK,True)
    label(c,42,524,f"Fit the incoming tongue into the underside socket. Lock each joint",11)
    label(c,42,508,f"with one M3 × {p.lock_length_mm:g} countersunk screw and an M3 nut. Use the centre",11)
    label(c,42,492,"hole to fasten the fitting to the board before routing the wires.",11)
    label(c,42,462,f"1 inlet    ·    {len(p.ports)} outgoing tongue{'s' if len(p.ports)>1 else ''}    ·    {len(p.ports)+1} tie passages",12,TEAL,True)
    c.drawImage(str(folder/"render.png"),43,90,440,345,mask="auto")
    label(c,42,67,f"Each {p.passage_width_mm:g} × {p.passage_height_mm:g} passage is {p.first_passage_mm:g} from its seam. Recess {p.side_recess:g} each side with R{p.tie_bend_radius_mm:g} turns.",11)
    line(c,42,49,858,49,"#BED2D0")
    label(c,42,30,"AI-generated CAD images and instructions. Errors possible.",9,GREY)
    label(c,858,30,"1",9,GREY,False,"right")
    save_sheet(c,folder,**kwargs)


def draw_sheet(folder,p,**kwargs):
    pdf = folder/"contact_sheet.pdf"
    c = Canvas(str(pdf),pagesize=(900,675), invariant=1)
    c.setTitle("OOBB zip-tie strip · Dimensional review")
    c.setAuthor("OOBB")
    label(c,42,620,"OOBB zip-tie strip",29,INK,True)
    label(c,858,621,f"Prototype {p.revision}    /    Dimensions in mm",11,GREY,False,"right")
    label(c,42,595,f"{p.width:g} × {p.height:g} OOBB units    ·    {p.w:g} wide × {p.l:g} installed × {p.depth:g} deep    ·    {p.l+p.tongue_reach_mm:g} overall including the puzzle tongue",13,GREY)
    line(c,42,580,858,580,TEAL,1.2)
    for x,heading in ((42,"Top face"),(470,"Underside")):
        label(c,x,552,heading,15,INK,True)
    plan(c,folder,p,75,False)
    plan(c,folder,p,484,True)
    label(c,42,344,f"First and last M3 mounts at {p.mounts[0]:g} and {p.mounts[-1]:g} from the socket end.",11)
    label(c,42,328,f"P1S print orientation    {p.print_angle_deg:g}° from the Y axis, without a brim.",11)
    label(c,470,344,f"Each {p.side_recess:g} recess guides a {p.tie_width_mm:g} × {p.tie_thickness_mm:g} tie around R{p.tie_bend_radius_mm:g} turns.",11)
    label(c,470,328,f"First and last passages at {p.passages[0]:g} and {p.passages[-1]:g} from the socket end.",11)
    line(c,42,311,858,311,"#BED2D0")
    label(c,42,285,"Two strips in use",15,INK,True)
    label(c,470,285,"Section through the joint",15,INK,True)
    c.setFillColor(HexColor(PAPER))
    c.rect(42,106,388,162,fill=1,stroke=0)
    c.drawImage(str(folder/"render.png"),42,106,388,162,mask="auto")
    joint(c,folder,p)
    across = p.l + p.passages[0]-p.passages[-1]
    label(c,42,85,f"Both rows repeat at {p.station_pitch_mm:g} mm. Between identical strips the",11)
    label(c,42,69,f"tie spacing is {across:g} mm and the board screws are {p.l+p.mounts[0]-p.mounts[-1]:g} mm apart.",11)
    label(c,470,85,"Seat the nut from below. Lower the socket over the tongue.",11)
    label(c,470,69,f"Tighten from above. Allow {p.socket_gap_mm:g} mm per side and {p.vertical_gap_mm:g} mm above.",11)
    line(c,42,49,858,49,"#BED2D0")
    label(c,42,30,"AI-generated CAD images and instructions. Errors possible.",9,GREY)
    label(c,858,30,"1",9,GREY,False,"right")
    save_sheet(c,folder,**kwargs)


def publish_strip(record,part_id,title,**kwargs):
    folder = ROOT / "parts" / part_id
    p = layout(**record)
    render_strip(folder,title,p,**kwargs)
    tie_section(folder,p,**kwargs)
    if p.fitting:
        branch_sheet(folder,p,title,**kwargs)
    else:
        draw_sheet(folder,p,**kwargs)


def family_sheets(entries,**kwargs):
    """Collect the production sheets in catalogue order without changing the single prints."""
    destination = ROOT / "output/2_width/zip_tie_review.pdf"
    with fitz.open() as family:
        for record,identity,title in entries:
            if record["trunking_kind"] != "zip_tie":
                continue
            with fitz.open(ROOT/"parts"/identity/"contact_sheet.pdf") as source:
                family.insert_pdf(source)
        if family.page_count:
            family.set_metadata({"title":"OOBB zip-tie strips and junctions","author":"OOBB"})
            family.save(destination,garbage=3,deflate=True,no_new_id=True)
