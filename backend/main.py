from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import qrcode
import io
import base64
import os

app = FastAPI(title="Notebook Coverpage Designer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class LogoData(BaseModel):
    id: str
    x: float
    y: float
    scale: float

class CoverData(BaseModel):
    brandName: str = "ThinkReal"
    tagline: str = "Premium Notebooks for Bright Ideas"
    companyName: str = "SURYAWANSHI ENTERPRISES"
    addressLine1: str = "Sausar, Dist. Pandhurna,"
    addressLine2: str = "Madhya Pradesh, India - 480106"
    email: str = "suryawanshienterprises0403@gmail.com"
    website: str = "www.thinkrealnotebook.in"
    instagram: str = "@thinkreal_notebook"
    page1: str = "150 PAGES"
    mrp1: str = "100"
    page2: str = "200 PAGES"
    mrp2: str = "120"
    page3: str = "300 PAGES"
    mrp3: str = "160"
    page4: str = "400 PAGES"
    mrp4: str = "210"
    page5: str = "500 PAGES"
    mrp5: str = "260"
    
    # New fields for full cover generation
    frontTemplateSvg: str = ""
    backTemplateSvg: str = ""
    coverSize: str = "A5"
    spineGap: float = 0.0
    logos: List[LogoData] = []
    
    # Transformation properties for custom uploaded templates
    frontTemplateX: float = 0.0
    frontTemplateY: float = 0.0
    frontTemplateScale: float = 1.0
    backTemplateX: float = 0.0
    backTemplateY: float = 0.0
    backTemplateScale: float = 1.0
    
    # Transformation properties for built-in back page details template
    detailsBackX: float = 106.0
    detailsBackY: float = 225.0
    detailsBackScale: float = 0.70
    
    # Transformation properties for the brand logo on front cover
    brandLogoX: float = 400.0
    brandLogoY: float = 50.0
    brandLogoScale: float = 1.0
    
    # Notebook details badge
    notebookType: str = "A4 Spiral Notebook"
    notebookBadgeX: float = 0.0
    notebookBadgeY: float = 900.0
    notebookBadgeWidth: float = 170.0

def generate_qr_base64(data: str, fill_color: str = "black") -> str:
    if not data:
        return ""
    if not data.startswith("http"):
        data = "https://" + data
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=0
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fill_color, back_color="transparent")
    
    # Save to a bytes buffer
    buffered = io.BytesIO()
    img.save(buffered, format="PNG")
    # Encode as base64
    img_str = base64.b64encode(buffered.getvalue()).decode()
    return f"data:image/png;base64,{img_str}"

def sanitize_and_fit_svg(svg_str: str, preserve_ratio: str = 'none') -> str:
    if not svg_str:
        return ""
    
    # If the user uploaded a direct raster image (PNG/JPG as base64)
    if svg_str.startswith('data:image/'):
        return f'<svg width="100%" height="100%" preserveAspectRatio="{preserve_ratio}"><image href="{svg_str}" width="100%" height="100%" preserveAspectRatio="{preserve_ratio}" /></svg>'

    import re
    # Strip XML declaration and doctype
    svg_str = re.sub(r'<\?xml[^>]*\?>', '', svg_str)
    svg_str = re.sub(r'<!DOCTYPE[^>]*>', '', svg_str)
    
    def replacer(match):
        attrs = match.group(1)
        # Remove existing width, height, and preserveAspectRatio
        attrs_clean = re.sub(r'(?i)\b(?:width|height|preserveAspectRatio)\s*=\s*["\'][^"\']*["\']', '', attrs)
        
        # Check if viewBox exists
        viewbox_match = re.search(r'(?i)viewBox\s*=\s*["\']([^"\']+)["\']', attrs)
        if not viewbox_match:
            # Try to derive viewBox from width and height
            width_match = re.search(r'(?i)\bwidth\s*=\s*["\']\s*([0-9.]+)[a-zA-Z%]*\s*["\']', attrs)
            height_match = re.search(r'(?i)\bheight\s*=\s*["\']\s*([0-9.]+)[a-zA-Z%]*\s*["\']', attrs)
            if width_match and height_match:
                w = float(width_match.group(1))
                h = float(height_match.group(1))
                attrs_clean += f' viewBox="0 0 {w} {h}"'
            else:
                # Extreme fallback: look for the first <image> tag in the entire document
                img_w_match = re.search(r'(?i)<image[^>]*\bwidth\s*=\s*["\']\s*([0-9.]+)[a-zA-Z%]*\s*["\']', svg_str)
                img_h_match = re.search(r'(?i)<image[^>]*\bheight\s*=\s*["\']\s*([0-9.]+)[a-zA-Z%]*\s*["\']', svg_str)
                if img_w_match and img_h_match:
                    w = float(img_w_match.group(1))
                    h = float(img_h_match.group(1))
                    attrs_clean += f' viewBox="0 0 {w} {h}"'
                
        # Force scaling properties
        attrs_clean += f' width="100%" height="100%" preserveAspectRatio="{preserve_ratio}"'
        return f'<svg{attrs_clean}>'
        
    svg_str = re.sub(r'<svg([^>]*)>', replacer, svg_str, count=1, flags=re.IGNORECASE)
    
    # To prevent nested elements (like raster <image>s exported by Figma/Illustrator) from 
    # breaking the uniform scaling and causing internal cropping, force them to match the preserve_ratio.
    def force_aspect_replacer(match):
        tag_start = match.group(1)
        # Remove any existing preserveAspectRatio
        clean_tag = re.sub(r'(?i)\bpreserveAspectRatio\s*=\s*["\'][^"\']*["\']', '', tag_start)
        return f'{clean_tag} preserveAspectRatio="{preserve_ratio}"'

    # Apply to all <image> tags
    svg_str = re.sub(r'(?i)(<image\b[^>]*?)(\/?>)', lambda m: force_aspect_replacer(m) + m.group(2), svg_str)
    
    return svg_str

@app.post("/api/preview")
def generate_preview(data: CoverData):
    template_path = os.path.join(os.path.dirname(__file__), "..", "templates", "back_template.svg")
    try:
        with open(template_path, "r", encoding="utf-8") as f:
            svg_content = f.read()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error reading template: {str(e)}")

    front_template_path = os.path.join(os.path.dirname(__file__), "..", "templates", "front_template.svg")
    try:
        with open(front_template_path, "r", encoding="utf-8") as f:
            front_details_svg = f.read()
    except:
        front_details_svg = ""

    # Replace basic text placeholders
    replacements = {
        "{{BRAND_NAME}}": data.brandName,
        "{{TAGLINE}}": data.tagline,
        "{{COMPANY_NAME}}": data.companyName,
        "{{ADDRESS_LINE_1}}": data.addressLine1,
        "{{ADDRESS_LINE_2}}": data.addressLine2,
        "{{EMAIL}}": data.email,
        "{{WEBSITE}}": data.website,
        "{{INSTAGRAM}}": data.instagram,
        "{{PAGE_1}}": data.page1,
        "{{MRP_1}}": data.mrp1,
        "{{PAGE_2}}": data.page2,
        "{{MRP_2}}": data.mrp2,
        "{{PAGE_3}}": data.page3,
        "{{MRP_3}}": data.mrp3,
        "{{PAGE_4}}": data.page4,
        "{{MRP_4}}": data.mrp4,
        "{{PAGE_5}}": data.page5,
        "{{MRP_5}}": data.mrp5,
    }

    for key, val in replacements.items():
        svg_content = svg_content.replace(key, val)

    # Generate QR codes
    website_qr = generate_qr_base64(data.website, fill_color="#1a1a1a")
    instagram_qr = generate_qr_base64(f"instagram.com/{data.instagram.replace('@', '')}", fill_color="#e1306c")

    # Inject QR code images into the SVG
    website_qr_svg = f'<image href="{website_qr}" x="0" y="0" width="100" height="100" />'
    instagram_qr_svg = f'<image href="{instagram_qr}" x="0" y="0" width="100" height="100" />'

    # Load Logo SVGs
    def load_logo(filename):
        path = os.path.join(os.path.dirname(__file__), '..', 'svgs', filename)
        try:
            with open(path, 'r', encoding='utf-8') as f:
                raw_svg = f.read()
            import re
            raw_svg = re.sub(r'<\?xml[^>]*\?>', '', raw_svg)
            raw_svg = re.sub(r'<!DOCTYPE[^>]*>', '', raw_svg)
            
            def logo_replacer(match):
                attrs = match.group(1)
                attrs_clean = re.sub(r'(?i)\b(?:width|height|preserveAspectRatio)\s*=\s*["\'][^"\']*["\']', '', attrs)
                w, h = 280, 100
                viewbox_match = re.search(r'(?i)viewBox\s*=\s*["\']([^"\']+)["\']', attrs)
                if viewbox_match:
                    parts = viewbox_match.group(1).replace(',', ' ').split()
                    if len(parts) >= 4:
                        w, h = float(parts[2]), float(parts[3])
                else:
                    width_match = re.search(r'(?i)\bwidth\s*=\s*["\']\s*([0-9.]+)[a-zA-Z%]*\s*["\']', attrs)
                    height_match = re.search(r'(?i)\bheight\s*=\s*["\']\s*([0-9.]+)[a-zA-Z%]*\s*["\']', attrs)
                    if width_match and height_match:
                        w, h = float(width_match.group(1)), float(height_match.group(1))
                        attrs_clean += f' viewBox="0 0 {w} {h}"'
                
                aspect_ratio = w / h if h > 0 else 1
                base_width = 280
                base_height = base_width / aspect_ratio
                attrs_clean += f' width="{base_width}" height="{base_height}" preserveAspectRatio="xMidYMid meet"'
                return f'<svg{attrs_clean}>'

            svg = re.sub(r'<svg([^>]*)>', logo_replacer, raw_svg, count=1, flags=re.IGNORECASE)
            svg = re.sub(r'<rect[^>]*fill="(?:#ededed|#ffffff|white)"[^>]*/>', '', svg, count=1, flags=re.IGNORECASE)
            return svg
        except Exception as e:
            print(f"Error loading logo {filename}: {e}")
            return ""

    back_logo_svg = load_logo('logo and text.svg')
    front_logo_svg = load_logo('logo_with_boundary.svg')

    # Replace placeholders with images
    svg_content = svg_content.replace('{{WEBSITE_QR}}', website_qr_svg)
    svg_content = svg_content.replace('{{INSTAGRAM_QR}}', instagram_qr_svg)
    if back_logo_svg:
        svg_content = svg_content.replace('{{BRAND_LOGO}}', back_logo_svg)
    else:
        svg_content = svg_content.replace('{{BRAND_LOGO}}', '')

    # Sanitize our dynamic details templates so they fit proportionally (centered)
    custom_details_svg = sanitize_and_fit_svg(svg_content, preserve_ratio='xMidYMid meet')
    front_overlay_svg = sanitize_and_fit_svg(front_details_svg, preserve_ratio='xMidYMid meet')
    
    # Sanitize user-uploaded graphics so they exactly stretch to fill the cover (no cropping)
    user_back_bg = sanitize_and_fit_svg(data.backTemplateSvg, preserve_ratio='none')
    user_front_bg = sanitize_and_fit_svg(data.frontTemplateSvg, preserve_ratio='none')

    if data.coverSize == "A5":
        width_in = 14.1
        height_in = 9.65
    else: # A4
        width_in = 16.55
        height_in = 11.5

    spine = data.spineGap
    half_width = (width_in - spine) / 2
    
    total_w_px = int(width_in * 100)
    total_h_px = int(height_in * 100)
    half_w_px = int(half_width * 100)
    spine_px = int(spine * 100)

    # Build master SVG
    master_svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w_px} {total_h_px}" width="{width_in}in" height="{height_in}in">'
    
    # Background (optional, but ensures transparency is respected if embedded)
    
    # Back Cover (Left Side)
    master_svg += f'<svg x="0" y="0" width="{half_w_px}" height="{total_h_px}" overflow="hidden">'
    if user_back_bg:
        master_svg += f'<g id="drag_backTemplateX_backTemplateY" style="cursor: move;" transform="translate({data.backTemplateX}, {data.backTemplateY}) scale({data.backTemplateScale})">{user_back_bg}</g>'
    if custom_details_svg:
        details_w = int(half_w_px * data.detailsBackScale)
        details_h = int(total_h_px * data.detailsBackScale)
        master_svg += f'<g id="drag_detailsBackX_detailsBackY" style="cursor: move;" transform="translate({data.detailsBackX}, {data.detailsBackY})">'
        master_svg += f'<svg x="0" y="0" width="{details_w}" height="{details_h}" overflow="hidden">{custom_details_svg}</svg>'
        master_svg += f'</g>'
    master_svg += '</svg>'
    
    # Spine
    if spine > 0:
        master_svg += f'<rect x="{half_w_px}" y="0" width="{spine_px}" height="{total_h_px}" fill="none" stroke="#ccc" stroke-dasharray="4" />'
        
    # Front Cover (Right Side)
    front_x = half_w_px + spine_px
    master_svg += f'<svg x="{front_x}" y="0" width="{half_w_px}" height="{total_h_px}" overflow="hidden">'
    if user_front_bg:
        master_svg += f'<g id="drag_frontTemplateX_frontTemplateY" style="cursor: move;" transform="translate({data.frontTemplateX}, {data.frontTemplateY}) scale({data.frontTemplateScale})">{user_front_bg}</g>'
    if front_overlay_svg:
        master_svg += front_overlay_svg
    if front_logo_svg:
        master_svg += f'<g id="drag_brandLogoX_brandLogoY" style="cursor: move;" transform="translate({data.brandLogoX}, {data.brandLogoY}) scale({data.brandLogoScale})">{front_logo_svg}</g>'
        
    # Notebook Details Badge (Bottom Left of Front Cover)
    if data.notebookType:
        master_svg += f'<g id="drag_notebookBadgeX_notebookBadgeY" style="cursor: move;" transform="translate({data.notebookBadgeX}, {data.notebookBadgeY})">'
        master_svg += f'<rect x="0" y="0" width="{data.notebookBadgeWidth}" height="40" fill="#080808" />'
        master_svg += f'<text x="20" y="22" font-family="Inter, sans-serif" font-size="12" font-weight="600" fill="#ffffff">{data.notebookType}</text>'
        master_svg += f'<line x1="20" y1="30" x2="80" y2="30" stroke="#d4af37" stroke-width="1.5" />'
        master_svg += f'</g>'
        
    master_svg += '</svg>'

    master_svg += '</svg>'

    return {"svg": master_svg}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
