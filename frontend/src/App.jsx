import { useState, useEffect, useRef } from 'react'
import './index.css'

function App() {
  const [formData, setFormData] = useState({
    brandName: "ThinkReal",
    tagline: "Premium Notebooks for Bright Ideas",
    companyName: "SURYAWANSHI ENTERPRISES",
    addressLine1: "Sausar, Dist. Pandhurna,",
    addressLine2: "Madhya Pradesh, India - 480106",
    email: "suryawanshienterprises0403@gmail.com",
    website: "www.thinkrealnotebook.in",
    instagram: "@thinkreal_notebook",
    phone: "8770468016",
    page1: "150 PAGES",
    mrp1: "₹100",
    page2: "200 PAGES",
    mrp2: "₹120",
    page3: "300 PAGES",
    mrp3: "₹160",
    page4: "400 PAGES",
    mrp4: "₹210",
    page5: "500 PAGES",
    mrp5: "₹260",
    frontTemplateSvg: "",
    backTemplateSvg: "",
    frontTemplateX: 0,
    frontTemplateY: 0,
    frontTemplateScale: 1.0,
    backTemplateX: 0,
    backTemplateY: 0,
    backTemplateScale: 1.0,
    detailsBackX: 106,
    detailsBackY: 225,
    detailsBackScale: 0.70,
    brandLogoX: 400,
    brandLogoY: 50,
    brandLogoScale: 1.0,
    notebookType: "A4 Spiral Notebook",
    notebookBadgeX: 0,
    notebookBadgeY: 900,
    notebookBadgeWidth: 170,
    coverSize: "A5",
    spineGap: 0
  });

  const [svgContent, setSvgContent] = useState('');
  const [isLoading, setIsLoading] = useState(true);
  const [exportSettings, setExportSettings] = useState({
    mode: 'dpi',       // 'dpi', 'scale', 'custom'
    dpi: 300,
    scale: 2,
    customWidth: 4000,
    customHeight: 2800,
    unit: 'pixels',    // 'pixels' or 'inches'
    quality: 100       // 1-100 for JPG/PDF
  });

  // Debounced API call to backend
  useEffect(() => {
    const fetchPreview = async () => {
      setIsLoading(true);
      try {
        const res = await fetch('http://localhost:8000/api/preview', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify(formData)
        });
        const data = await res.json();
        if (data.svg) {
          setSvgContent(data.svg);
        }
      } catch (err) {
        console.error("Error fetching preview:", err);
      } finally {
        setIsLoading(false);
      }
    };

    const debounceTimer = setTimeout(fetchPreview, 300);
    return () => clearTimeout(debounceTimer);
  }, [formData]);

  const handleChange = (e) => {
    const { name, type } = e.target;
    const value = type === 'number' ? parseFloat(e.target.value) || 0 : e.target.value;
    
    if (name === 'coverSize' && value !== formData.coverSize) {
      const oldW = formData.coverSize === 'A4' ? 1655 : 1410;
      const newW = value === 'A4' ? 1655 : 1410;
      const xRatio = newW / oldW;
      
      const oldH = formData.coverSize === 'A4' ? 1150 : 965;
      const newH = value === 'A4' ? 1150 : 965;
      const yRatio = newH / oldH;
      
      setFormData({
        ...formData,
        coverSize: value,
        frontTemplateX: Math.round(formData.frontTemplateX * xRatio),
        frontTemplateY: Math.round(formData.frontTemplateY * yRatio),
        frontTemplateScale: formData.frontTemplateScale,
        backTemplateX: Math.round(formData.backTemplateX * xRatio),
        backTemplateY: Math.round(formData.backTemplateY * yRatio),
        backTemplateScale: formData.backTemplateScale,
        detailsBackX: Math.round(formData.detailsBackX * xRatio),
        detailsBackY: Math.round(formData.detailsBackY * yRatio),
        detailsBackScale: formData.detailsBackScale,
        brandLogoX: Math.round(formData.brandLogoX * xRatio),
        brandLogoY: Math.round(formData.brandLogoY * yRatio),
        brandLogoScale: formData.brandLogoScale
      });
      return;
    }

    setFormData({
      ...formData,
      [name]: value
    });
  };

  const handleFileUpload = (e, targetField) => {
    const file = e.target.files[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = (event) => {
        setFormData(prev => ({
          ...prev,
          [targetField]: event.target.result,
          [`${targetField}Name`]: file.name
        }));
      };
      if (file.type.startsWith('image/') && file.type !== 'image/svg+xml') {
        reader.readAsDataURL(file);
      } else {
        reader.readAsText(file);
      }
    }
  };

  const handleDownloadSVG = () => {
    // Inject metadata into SVG before downloading
    // We use encodeURIComponent to ensure raw XML strings (like <?xml ?>) inside the formData
    // do not break the final SVG's XML parser.
    const encodedData = encodeURIComponent(JSON.stringify(formData));
    const metadataStr = `<metadata id="notebook-designer-data">${encodedData}</metadata>`;
    let finalSvgContent = svgContent;
    finalSvgContent = finalSvgContent.replace(/(<svg[^>]*>)/i, '$1\n' + metadataStr + '\n');
    
    let baseFilename = 'notebook_cover';
    const frontName = formData.frontTemplateSvgName ? formData.frontTemplateSvgName.split('.')[0] : '';
    const backName = formData.backTemplateSvgName ? formData.backTemplateSvgName.split('.')[0] : '';
    if (frontName || backName) {
      baseFilename = [frontName, backName].filter(Boolean).join('_') + '_cover';
    }

    const blob = new Blob([finalSvgContent], { type: 'image/svg+xml' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${baseFilename}.svg`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
  };
  
  const handleLoadProject = (e) => {
    const file = e.target.files[0];
    if (!file) return;
    
    const reader = new FileReader();
    reader.onload = (event) => {
      const content = event.target.result;
      const match = content.match(/<metadata id="notebook-designer-data">([\s\S]*?)<\/metadata>/);
      if (match && match[1]) {
        try {
          let dataStr = match[1].trim();
          // Check if it's URI encoded (encoded JSON starts with %7B for '{')
          if (dataStr.startsWith('%7B')) {
            dataStr = decodeURIComponent(dataStr);
          }
          const parsedData = JSON.parse(dataStr);
          setFormData(parsedData);
        } catch (err) {
          alert("Failed to parse project file. The file might be corrupted.");
        }
      } else {
        alert("This SVG does not contain notebook project data.");
      }
    };
    reader.readAsText(file);
    e.target.value = null;
  };

  const handleExportImage = async (format) => {
    const svgElement = document.querySelector('.preview-container svg');
    if (!svgElement) return;
    const svgData = new XMLSerializer().serializeToString(svgElement);
    const img = new Image();
    const svgBlob = new Blob([svgData], { type: 'image/svg+xml;charset=utf-8' });
    const url = URL.createObjectURL(svgBlob);
    
    img.onload = async () => {
      const canvas = document.createElement('canvas');
      const baseWidth = svgElement.viewBox.baseVal.width || svgElement.clientWidth;
      const baseHeight = svgElement.viewBox.baseVal.height || svgElement.clientHeight;
      const aspectRatio = baseWidth / baseHeight;
      
      let finalWidth, finalHeight;
      
      if (exportSettings.mode === 'dpi') {
        // DPI-based: use the physical inch dimensions from the SVG
        const widthInches = formData.coverSize === 'A5' ? 14.1 : 16.55;
        const heightInches = formData.coverSize === 'A5' ? 9.65 : 11.5;
        finalWidth = Math.round(widthInches * exportSettings.dpi);
        finalHeight = Math.round(heightInches * exportSettings.dpi);
      } else if (exportSettings.mode === 'custom') {
        if (exportSettings.unit === 'inches') {
          finalWidth = Math.round(exportSettings.customWidth * exportSettings.dpi);
          finalHeight = Math.round(exportSettings.customHeight * exportSettings.dpi);
        } else {
          finalWidth = exportSettings.customWidth;
          finalHeight = exportSettings.customHeight;
        }
      } else {
        // scale mode
        finalWidth = Math.round(baseWidth * exportSettings.scale);
        finalHeight = Math.round(baseHeight * exportSettings.scale);
      }
      
      canvas.width = finalWidth;
      canvas.height = finalHeight;
      const ctx = canvas.getContext('2d');
      
      if (format === 'jpg' || format === 'pdf') {
        ctx.fillStyle = '#ffffff';
        ctx.fillRect(0, 0, canvas.width, canvas.height);
      }
      
      ctx.drawImage(img, 0, 0, finalWidth, finalHeight);
      URL.revokeObjectURL(url);
      
      let baseFilename = 'notebook_cover';
      const frontName = formData.frontTemplateSvgName ? formData.frontTemplateSvgName.split('.')[0] : '';
      const backName = formData.backTemplateSvgName ? formData.backTemplateSvgName.split('.')[0] : '';
      if (frontName || backName) {
        baseFilename = [frontName, backName].filter(Boolean).join('_') + '_cover';
      }
      
      if (format === 'png' || format === 'jpg') {
        const quality = format === 'jpg' ? exportSettings.quality / 100 : undefined;
        const dataUrl = canvas.toDataURL(`image/${format === 'jpg' ? 'jpeg' : 'png'}`, quality);
        const a = document.createElement('a');
        a.href = dataUrl;
        a.download = `${baseFilename}_${finalWidth}x${finalHeight}.${format}`;
        a.click();
      } else if (format === 'pdf') {
        const { jsPDF } = await import('jspdf');
        const orientation = canvas.width > canvas.height ? 'l' : 'p';
        const pdf = new jsPDF({
          orientation: orientation,
          unit: 'px',
          format: [canvas.width, canvas.height]
        });
        pdf.addImage(canvas.toDataURL('image/jpeg', exportSettings.quality / 100), 'JPEG', 0, 0, canvas.width, canvas.height);
        pdf.save(`${baseFilename}_${finalWidth}x${finalHeight}.pdf`);
      }
    };
    img.src = url;
  };

  // --- Drag Engine ---
  const activeElementRef = useRef(null);
  
  useEffect(() => {
    const handleKeyDown = (e) => {
      if (!activeElementRef.current) return;
      
      const key = e.key;
      // Also ignore if user is typing in an input
      if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;
      
      if (key === '+' || key === '=' || key === '-' || key === '_') {
        const baseKey = activeElementRef.current.replace('X', ''); 
        const scaleKey = baseKey + 'Scale';
        const widthKey = baseKey + 'Width';
        
        setFormData(prev => {
          if (prev[scaleKey] !== undefined) {
             const step = 0.05;
             const direction = (key === '+' || key === '=') ? 1 : -1;
             const newValue = Math.max(0.05, (parseFloat(prev[scaleKey]) || 1) + (step * direction));
             return { ...prev, [scaleKey]: parseFloat(newValue.toFixed(2)) };
          } else if (prev[widthKey] !== undefined) {
             const step = 5;
             const direction = (key === '+' || key === '=') ? 1 : -1;
             const newValue = Math.max(10, (parseFloat(prev[widthKey]) || 100) + (step * direction));
             return { ...prev, [widthKey]: newValue };
          }
          return prev;
        });
      }
    };
    
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, []);

  const dragState = useRef({
    isDragging: false,
    elementId: null,
    startX: 0,
    startY: 0,
    initialElementX: 0,
    initialElementY: 0,
    stateKeys: [],
    targetElement: null
  });

  const handlePointerDown = (e) => {
    const target = e.target.closest('[id^="drag_"]');
    if (!target) return;
    
    const svgEl = document.querySelector('.preview-container svg');
    if (!svgEl) return;
    
    e.preventDefault();
    
    const pt = svgEl.createSVGPoint();
    pt.x = e.clientX;
    pt.y = e.clientY;
    const svgP = pt.matrixTransform(svgEl.getScreenCTM().inverse());
    
    const parts = target.id.split('_');
    if (parts.length !== 3) return;
    
    const keyX = parts[1];
    const keyY = parts[2];
    
    const currentTransform = target.getAttribute('transform') || '';
    const scaleMatch = currentTransform.match(/scale\([^)]+\)/);
    const initialScaleStr = scaleMatch ? ` ${scaleMatch[0]}` : '';
    
    dragState.current = {
      isDragging: true,
      elementId: target.id,
      startX: svgP.x,
      startY: svgP.y,
      initialElementX: parseFloat(formData[keyX]) || 0,
      initialElementY: parseFloat(formData[keyY]) || 0,
      stateKeys: [keyX, keyY],
      targetElement: target,
      initialScaleStr: initialScaleStr
    };
    
    activeElementRef.current = keyX;
  };

  const handlePointerMove = (e) => {
    if (!dragState.current.isDragging) return;
    
    const svgEl = document.querySelector('.preview-container svg');
    if (!svgEl) return;
    
    const pt = svgEl.createSVGPoint();
    pt.x = e.clientX;
    pt.y = e.clientY;
    const svgP = pt.matrixTransform(svgEl.getScreenCTM().inverse());
    
    const dx = svgP.x - dragState.current.startX;
    const dy = svgP.y - dragState.current.startY;
    
    const newX = dragState.current.initialElementX + dx;
    const newY = dragState.current.initialElementY + dy;
    
    const target = dragState.current.targetElement;
    if (target) {
      target.setAttribute('transform', `translate(${newX}, ${newY})${dragState.current.initialScaleStr}`);
    }
  };

  const handlePointerUp = (e) => {
    if (!dragState.current.isDragging) return;
    
    const svgEl = document.querySelector('.preview-container svg');
    if (!svgEl) {
        dragState.current.isDragging = false;
        return;
    }
    
    const pt = svgEl.createSVGPoint();
    pt.x = e.clientX;
    pt.y = e.clientY;
    const svgP = pt.matrixTransform(svgEl.getScreenCTM().inverse());
    
    const dx = svgP.x - dragState.current.startX;
    const dy = svgP.y - dragState.current.startY;
    
    const newX = dragState.current.initialElementX + dx;
    const newY = dragState.current.initialElementY + dy;
    
    setFormData(prev => ({
      ...prev,
      [dragState.current.stateKeys[0]]: Math.round(newX),
      [dragState.current.stateKeys[1]]: Math.round(newY)
    }));
    
    dragState.current.isDragging = false;
    dragState.current.targetElement = null;
  };

  return (
    <div className="app-container">
      <div className="sidebar">
        <h1>Coverpage Designer</h1>
        
        <div className="form-group" style={{ marginBottom: '20px' }}>
           <label style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center'}}>
             Load Project
             <span style={{fontSize: '10px', fontWeight: 'normal', color: '#3b82f6', textTransform: 'none'}}>Supports Exported SVGs</span>
           </label>
           <input type="file" accept=".svg" onChange={handleLoadProject} style={{border: '1px dashed #3b82f6', background: 'rgba(59,130,246,0.1)'}} />
        </div>
        
        <div className="section-title" style={{marginTop: 0}}>Layout & Templates</div>
        <div className="form-group">
          <label>Cover Size</label>
          <select name="coverSize" value={formData.coverSize} onChange={handleChange}>
            <option value="A5">A/5 (14.1 x 9.65 inch)</option>
            <option value="A4">A/4 (16.55 x 11.5 inch)</option>
          </select>
        </div>
        <div className="form-group">
          <label>Spine Gap (inches)</label>
          <input type="number" step="0.1" name="spineGap" value={formData.spineGap} onChange={handleChange} />
        </div>
        <div className="form-group">
          <label>Front Page Background (SVG/PNG/JPG)</label>
          <input type="file" accept=".svg,.png,.jpg,.jpeg" onChange={(e) => handleFileUpload(e, 'frontTemplateSvg')} />
          {formData.frontTemplateSvg && (
            <details style={{marginTop: '10px', background: 'rgba(0, 0, 0, 0.2)', border: '1px solid rgba(255,255,255,0.1)', borderRadius: '5px'}}>
              <summary style={{padding: '5px', cursor: 'pointer', fontSize: '14px', fontWeight: 'bold'}}>Adjust Front Template</summary>
              <div style={{padding: '10px', display: 'flex', gap: '10px'}}>
                <div style={{flex: 1}}>
                  <label style={{fontSize: '12px'}}>X Position</label>
                  <input type="number" name="frontTemplateX" value={formData.frontTemplateX} onChange={handleChange} />
                </div>
                <div style={{flex: 1}}>
                  <label style={{fontSize: '12px'}}>Y Position</label>
                  <input type="number" name="frontTemplateY" value={formData.frontTemplateY} onChange={handleChange} />
                </div>
                <div style={{flex: 1}}>
                  <label style={{fontSize: '12px'}}>Scale</label>
                  <input type="number" step="0.05" name="frontTemplateScale" value={formData.frontTemplateScale} onChange={handleChange} />
                </div>
              </div>
              <div style={{padding: '0 10px 10px 10px'}}>
                <button type="button" 
                  onClick={() => setFormData(prev => ({ ...prev, frontTemplateX: 0, frontTemplateY: 0, frontTemplateScale: 1.0 }))}
                  style={{width: '100%', padding: '6px', fontSize: '12px', background: 'rgba(239,68,68,0.2)', color: '#ef4444', border: '1px solid rgba(239,68,68,0.5)', borderRadius: '4px', cursor: 'pointer', boxSizing: 'border-box'}}
                >
                  Reset to Default
                </button>
              </div>
            </details>
          )}
        </div>
        <div className="form-group">
          <label>Back Page Background (SVG/PNG/JPG)</label>
          <input type="file" accept=".svg,.png,.jpg,.jpeg" onChange={(e) => handleFileUpload(e, 'backTemplateSvg')} />
          {formData.backTemplateSvg && (
            <details style={{marginTop: '10px', background: 'rgba(0, 0, 0, 0.2)', border: '1px solid rgba(255,255,255,0.1)', borderRadius: '5px'}}>
              <summary style={{padding: '5px', cursor: 'pointer', fontSize: '14px', fontWeight: 'bold'}}>Adjust Back Template</summary>
              <div style={{padding: '10px', display: 'flex', gap: '10px'}}>
                <div style={{flex: 1}}>
                  <label style={{fontSize: '12px'}}>X Position</label>
                  <input type="number" name="backTemplateX" value={formData.backTemplateX} onChange={handleChange} />
                </div>
                <div style={{flex: 1}}>
                  <label style={{fontSize: '12px'}}>Y Position</label>
                  <input type="number" name="backTemplateY" value={formData.backTemplateY} onChange={handleChange} />
                </div>
                <div style={{flex: 1}}>
                  <label style={{fontSize: '12px'}}>Scale</label>
                  <input type="number" step="0.05" name="backTemplateScale" value={formData.backTemplateScale} onChange={handleChange} />
                </div>
              </div>
              <div style={{padding: '0 10px 10px 10px'}}>
                <button type="button" 
                  onClick={() => {
                    const total_w_px = formData.coverSize === 'A5' ? 1410 : 1655;
                    const half_w_px = total_w_px / 2;
                    const x = (half_w_px - (half_w_px * formData.backTemplateScale)) / 2;
                    setFormData(prev => ({ ...prev, backTemplateX: Math.round(x) }));
                  }}
                  style={{width: '100%', padding: '6px', fontSize: '12px', background: 'rgba(59,130,246,0.3)', color: 'white', border: '1px solid rgba(59,130,246,0.5)', borderRadius: '4px', cursor: 'pointer', boxSizing: 'border-box', marginBottom: '6px'}}
                >
                  Center Horizontally
                </button>
                <button type="button" 
                  onClick={() => setFormData(prev => ({ ...prev, backTemplateX: 0, backTemplateY: 0, backTemplateScale: 1.0 }))}
                  style={{width: '100%', padding: '6px', fontSize: '12px', background: 'rgba(239,68,68,0.2)', color: '#ef4444', border: '1px solid rgba(239,68,68,0.5)', borderRadius: '4px', cursor: 'pointer', boxSizing: 'border-box'}}
                >
                  Reset to Default
                </button>
              </div>
            </details>
          )}
        </div>

        <div className="section-title">Brand Info</div>
        <div className="form-group">
          <label>Notebook Details (Front Page Bottom)</label>
          <input type="text" name="notebookType" value={formData.notebookType} onChange={handleChange} />
        </div>
        
        <details style={{marginBottom: '10px', background: 'rgba(0, 0, 0, 0.2)', border: '1px solid rgba(255,255,255,0.1)', borderRadius: '5px'}}>
          <summary style={{padding: '8px', cursor: 'pointer', fontSize: '14px', fontWeight: 'bold'}}>Notebook Details Badge Layout</summary>
          <div style={{padding: '10px'}}>
            <div style={{display: 'flex', gap: '10px'}}>
              <div style={{flex: 1}}>
                <label style={{fontSize: '11px'}}>X Position</label>
                <input type="number" name="notebookBadgeX" value={formData.notebookBadgeX} onChange={handleChange} />
              </div>
              <div style={{flex: 1}}>
                <label style={{fontSize: '11px'}}>Y Position</label>
                <input type="number" name="notebookBadgeY" value={formData.notebookBadgeY} onChange={handleChange} />
              </div>
              <div style={{flex: 1}}>
                <label style={{fontSize: '11px'}}>Width</label>
                <input type="number" name="notebookBadgeWidth" value={formData.notebookBadgeWidth} onChange={handleChange} />
              </div>
            </div>
            <div style={{marginTop: '10px'}}>
              <button type="button" 
                onClick={() => setFormData(prev => ({ ...prev, notebookBadgeX: 0, notebookBadgeY: 900, notebookBadgeWidth: 170 }))}
                style={{width: '100%', padding: '6px', fontSize: '12px', background: 'rgba(239,68,68,0.2)', color: '#ef4444', border: '1px solid rgba(239,68,68,0.5)', borderRadius: '4px', cursor: 'pointer', boxSizing: 'border-box'}}
              >
                Reset to Default
              </button>
            </div>
          </div>
        </details>
        
        <details style={{marginBottom: '10px', background: 'rgba(0, 0, 0, 0.2)', border: '1px solid rgba(255,255,255,0.1)', borderRadius: '5px'}}>
          <summary style={{padding: '8px', cursor: 'pointer', fontSize: '14px', fontWeight: 'bold'}}>Front Page Logo Layout</summary>
          <div style={{padding: '10px'}}>
            <div style={{display: 'flex', gap: '10px'}}>
              <div style={{flex: 1}}>
                <label style={{fontSize: '11px'}}>X Position</label>
                <input type="number" name="brandLogoX" value={formData.brandLogoX} onChange={handleChange} />
              </div>
              <div style={{flex: 1}}>
                <label style={{fontSize: '11px'}}>Y Position</label>
                <input type="number" name="brandLogoY" value={formData.brandLogoY} onChange={handleChange} />
              </div>
              <div style={{flex: 1}}>
                <label style={{fontSize: '11px'}}>Scale</label>
                <input type="number" step="0.05" name="brandLogoScale" value={formData.brandLogoScale} onChange={handleChange} />
              </div>
            </div>
            <div style={{marginTop: '10px'}}>
              <button type="button" 
                onClick={() => setFormData(prev => ({ ...prev, brandLogoX: 400, brandLogoY: 50, brandLogoScale: 1.0 }))}
                style={{width: '100%', padding: '6px', fontSize: '12px', background: 'rgba(239,68,68,0.2)', color: '#ef4444', border: '1px solid rgba(239,68,68,0.5)', borderRadius: '4px', cursor: 'pointer', boxSizing: 'border-box'}}
              >
                Reset to Default
              </button>
            </div>
          </div>
        </details>
        
        <details style={{marginBottom: '15px', background: 'rgba(0, 0, 0, 0.2)', border: '1px solid rgba(255,255,255,0.1)', borderRadius: '5px'}}>
          <summary style={{padding: '8px', cursor: 'pointer', fontSize: '14px', fontWeight: 'bold'}}>Adjust Back Page Layout</summary>
          <div style={{padding: '10px'}}>
            <div style={{display: 'flex', gap: '10px'}}>
              <div style={{flex: 1}}>
                <label style={{fontSize: '11px'}}>X Position</label>
                <input type="number" name="detailsBackX" value={formData.detailsBackX} onChange={handleChange} />
              </div>
              <div style={{flex: 1}}>
                <label style={{fontSize: '11px'}}>Y Position</label>
                <input type="number" name="detailsBackY" value={formData.detailsBackY} onChange={handleChange} />
              </div>
              <div style={{flex: 1}}>
                <label style={{fontSize: '11px'}}>Scale</label>
                <input type="number" step="0.05" name="detailsBackScale" value={formData.detailsBackScale} onChange={handleChange} />
              </div>
            </div>
            <div style={{marginTop: '10px'}}>
              <button type="button" 
                onClick={() => {
                  const total_w_px = formData.coverSize === 'A5' ? 1410 : 1655;
                  const half_w_px = total_w_px / 2;
                  const x = (half_w_px - (half_w_px * formData.detailsBackScale)) / 2;
                  setFormData(prev => ({ ...prev, detailsBackX: Math.round(x) }));
                }}
                style={{width: '100%', padding: '6px', fontSize: '12px', background: 'rgba(59,130,246,0.3)', color: 'white', border: '1px solid rgba(59,130,246,0.5)', borderRadius: '4px', cursor: 'pointer', boxSizing: 'border-box', marginBottom: '6px'}}
              >
                Center Horizontally
              </button>
              <button type="button" 
                onClick={() => setFormData(prev => ({ ...prev, detailsBackX: 106, detailsBackY: 225, detailsBackScale: 0.70 }))}
                style={{width: '100%', padding: '6px', fontSize: '12px', background: 'rgba(239,68,68,0.2)', color: '#ef4444', border: '1px solid rgba(239,68,68,0.5)', borderRadius: '4px', cursor: 'pointer', boxSizing: 'border-box'}}
              >
                Reset to Default
              </button>
            </div>
          </div>
        </details>
        <div className="form-group">
          <label>Brand Name</label>
          <input name="brandName" value={formData.brandName} onChange={handleChange} />
        </div>
        <div className="form-group">
          <label>Tagline</label>
          <input name="tagline" value={formData.tagline} onChange={handleChange} />
        </div>


        <div className="section-title">Manufacturer Details</div>
        <div className="form-group">
          <label>Company Name</label>
          <input name="companyName" value={formData.companyName} onChange={handleChange} />
        </div>
        <div className="form-group">
          <label>Address Line 1</label>
          <input name="addressLine1" value={formData.addressLine1} onChange={handleChange} />
        </div>
        <div className="form-group">
          <label>Address Line 2</label>
          <input name="addressLine2" value={formData.addressLine2} onChange={handleChange} />
        </div>

        <div className="section-title">Contact Info</div>
        <div className="form-group">
          <label>Email</label>
          <input name="email" value={formData.email} onChange={handleChange} />
        </div>
        <div className="form-group">
          <label>Website (For QR)</label>
          <input name="website" value={formData.website} onChange={handleChange} />
        </div>
        <div className="form-group">
          <label>Instagram Handle (For QR)</label>
          <input name="instagram" value={formData.instagram} onChange={handleChange} />
        </div>


        <div className="section-title">Pricing & Pages</div>
        <div className="grid-2">
          <div className="form-group">
            <label>Col 1 Pages</label>
            <input name="page1" value={formData.page1} onChange={handleChange} />
          </div>
          <div className="form-group">
            <label>Col 1 MRP</label>
            <input name="mrp1" value={formData.mrp1} onChange={handleChange} />
          </div>
          <div className="form-group">
            <label>Col 2 Pages</label>
            <input name="page2" value={formData.page2} onChange={handleChange} />
          </div>
          <div className="form-group">
            <label>Col 2 MRP</label>
            <input name="mrp2" value={formData.mrp2} onChange={handleChange} />
          </div>
          <div className="form-group">
            <label>Col 3 Pages</label>
            <input name="page3" value={formData.page3} onChange={handleChange} />
          </div>
          <div className="form-group">
            <label>Col 3 MRP</label>
            <input name="mrp3" value={formData.mrp3} onChange={handleChange} />
          </div>
          <div className="form-group">
            <label>Col 4 Pages</label>
            <input name="page4" value={formData.page4} onChange={handleChange} />
          </div>
          <div className="form-group">
            <label>Col 4 MRP</label>
            <input name="mrp4" value={formData.mrp4} onChange={handleChange} />
          </div>
          <div className="form-group">
            <label>Col 5 Pages</label>
            <input name="page5" value={formData.page5} onChange={handleChange} />
          </div>
          <div className="form-group">
            <label>Col 5 MRP</label>
            <input name="mrp5" value={formData.mrp5} onChange={handleChange} />
          </div>
        </div>
        
      </div>

      <div className="main-content">
        {isLoading && !svgContent ? (
          <div>Loading preview...</div>
        ) : (
          <div className="preview-container" 
               dangerouslySetInnerHTML={{ __html: svgContent }} 
               onPointerDown={handlePointerDown} 
               onPointerMove={handlePointerMove} 
               onPointerUp={handlePointerUp} 
               onPointerLeave={handlePointerUp} />
        )}
        
        <div style={{width: '100%', maxWidth: '1200px', marginTop: '1.5rem'}}>
          <details style={{background: 'rgba(25, 30, 45, 0.7)', borderRadius: '8px', border: '1px solid rgba(255,255,255,0.1)'}}>
            <summary style={{padding: '12px 16px', cursor: 'pointer', fontWeight: '600', fontSize: '15px', color: '#f8fafc'}}>
              ⚙️ Export Settings
            </summary>
            <div style={{padding: '16px', borderTop: '1px solid rgba(255,255,255,0.1)'}}>
              
              {/* Mode selector */}
              <div style={{display: 'flex', gap: '8px', marginBottom: '16px'}}>
                {['dpi', 'scale', 'custom'].map(m => (
                  <button key={m} onClick={() => setExportSettings({...exportSettings, mode: m})}
                    style={{flex: 1, padding: '8px', borderRadius: '6px', border: exportSettings.mode === m ? '2px solid #3b82f6' : '1px solid rgba(255,255,255,0.2)', background: exportSettings.mode === m ? 'rgba(59,130,246,0.2)' : 'rgba(0,0,0,0.2)', color: '#f8fafc', cursor: 'pointer', fontWeight: exportSettings.mode === m ? '700' : '400', textTransform: 'uppercase', fontSize: '12px'}}>
                    {m === 'dpi' ? '📐 DPI Based' : m === 'scale' ? '🔍 Scale Multiplier' : '📏 Custom Size'}
                  </button>
                ))}
              </div>

              {/* DPI mode */}
              {exportSettings.mode === 'dpi' && (
                <div>
                  <label style={{fontSize: '12px', color: '#94a3b8', display: 'block', marginBottom: '6px'}}>DPI (Dots Per Inch)</label>
                  <div style={{display: 'flex', gap: '8px', marginBottom: '8px'}}>
                    {[150, 300, 600, 1200].map(d => (
                      <button key={d} onClick={() => setExportSettings({...exportSettings, dpi: d})}
                        style={{flex: 1, padding: '6px', borderRadius: '4px', border: exportSettings.dpi === d ? '2px solid #3b82f6' : '1px solid rgba(255,255,255,0.15)', background: exportSettings.dpi === d ? 'rgba(59,130,246,0.15)' : 'transparent', color: '#f8fafc', cursor: 'pointer', fontSize: '13px'}}>
                        {d}
                      </button>
                    ))}
                  </div>
                  <input type="number" value={exportSettings.dpi} onChange={e => setExportSettings({...exportSettings, dpi: parseInt(e.target.value) || 72})}
                    style={{width: '100%', padding: '8px', borderRadius: '6px', border: '1px solid rgba(255,255,255,0.15)', background: 'rgba(0,0,0,0.2)', color: '#f8fafc', fontSize: '14px'}} />
                  <div style={{fontSize: '11px', color: '#94a3b8', marginTop: '4px'}}>
                    Output: {Math.round((formData.coverSize === 'A5' ? 14.1 : 16.55) * exportSettings.dpi)} × {Math.round((formData.coverSize === 'A5' ? 9.65 : 11.5) * exportSettings.dpi)} px
                  </div>
                </div>
              )}

              {/* Scale mode */}
              {exportSettings.mode === 'scale' && (
                <div>
                  <label style={{fontSize: '12px', color: '#94a3b8', display: 'block', marginBottom: '6px'}}>Scale Multiplier</label>
                  <div style={{display: 'flex', gap: '8px', marginBottom: '8px'}}>
                    {[1, 2, 3, 4, 5].map(s => (
                      <button key={s} onClick={() => setExportSettings({...exportSettings, scale: s})}
                        style={{flex: 1, padding: '6px', borderRadius: '4px', border: exportSettings.scale === s ? '2px solid #3b82f6' : '1px solid rgba(255,255,255,0.15)', background: exportSettings.scale === s ? 'rgba(59,130,246,0.15)' : 'transparent', color: '#f8fafc', cursor: 'pointer', fontSize: '13px'}}>
                        {s}x
                      </button>
                    ))}
                  </div>
                  <input type="number" step="0.5" min="0.5" max="10" value={exportSettings.scale} onChange={e => setExportSettings({...exportSettings, scale: parseFloat(e.target.value) || 1})}
                    style={{width: '100%', padding: '8px', borderRadius: '6px', border: '1px solid rgba(255,255,255,0.15)', background: 'rgba(0,0,0,0.2)', color: '#f8fafc', fontSize: '14px'}} />
                </div>
              )}

              {/* Custom mode */}
              {exportSettings.mode === 'custom' && (
                <div>
                  <div style={{display: 'flex', gap: '8px', marginBottom: '10px'}}>
                    {['pixels', 'inches'].map(u => (
                      <button key={u} onClick={() => setExportSettings({...exportSettings, unit: u})}
                        style={{flex: 1, padding: '6px', borderRadius: '4px', border: exportSettings.unit === u ? '2px solid #3b82f6' : '1px solid rgba(255,255,255,0.15)', background: exportSettings.unit === u ? 'rgba(59,130,246,0.15)' : 'transparent', color: '#f8fafc', cursor: 'pointer', fontSize: '12px', textTransform: 'capitalize'}}>
                        {u}
                      </button>
                    ))}
                  </div>
                  <div style={{display: 'flex', gap: '10px', marginBottom: '8px'}}>
                    <div style={{flex: 1}}>
                      <label style={{fontSize: '11px', color: '#94a3b8'}}>Width ({exportSettings.unit})</label>
                      <input type="number" value={exportSettings.customWidth} onChange={e => setExportSettings({...exportSettings, customWidth: parseFloat(e.target.value) || 0})}
                        style={{width: '100%', padding: '6px', borderRadius: '4px', border: '1px solid rgba(255,255,255,0.15)', background: 'rgba(0,0,0,0.2)', color: '#f8fafc'}} />
                    </div>
                    <div style={{flex: 1}}>
                      <label style={{fontSize: '11px', color: '#94a3b8'}}>Height ({exportSettings.unit})</label>
                      <input type="number" value={exportSettings.customHeight} onChange={e => setExportSettings({...exportSettings, customHeight: parseFloat(e.target.value) || 0})}
                        style={{width: '100%', padding: '6px', borderRadius: '4px', border: '1px solid rgba(255,255,255,0.15)', background: 'rgba(0,0,0,0.2)', color: '#f8fafc'}} />
                    </div>
                  </div>
                  {exportSettings.unit === 'inches' && (
                    <div>
                      <label style={{fontSize: '11px', color: '#94a3b8'}}>DPI for conversion</label>
                      <input type="number" value={exportSettings.dpi} onChange={e => setExportSettings({...exportSettings, dpi: parseInt(e.target.value) || 72})}
                        style={{width: '100%', padding: '6px', borderRadius: '4px', border: '1px solid rgba(255,255,255,0.15)', background: 'rgba(0,0,0,0.2)', color: '#f8fafc'}} />
                      <div style={{fontSize: '11px', color: '#94a3b8', marginTop: '4px'}}>
                        Output: {Math.round(exportSettings.customWidth * exportSettings.dpi)} × {Math.round(exportSettings.customHeight * exportSettings.dpi)} px
                      </div>
                    </div>
                  )}
                </div>
              )}

              {/* Quality slider */}
              <div style={{marginTop: '16px'}}>
                <label style={{fontSize: '12px', color: '#94a3b8', display: 'block', marginBottom: '6px'}}>Quality: {exportSettings.quality}%</label>
                <input type="range" min="10" max="100" step="5" value={exportSettings.quality}
                  onChange={e => setExportSettings({...exportSettings, quality: parseInt(e.target.value)})}
                  style={{width: '100%', accentColor: '#3b82f6'}} />
                <div style={{display: 'flex', justifyContent: 'space-between', fontSize: '10px', color: '#64748b'}}>
                  <span>Smaller File</span><span>Max Quality</span>
                </div>
              </div>
            </div>
          </details>

          {/* Export buttons */}
          <div className="toolbar" style={{flexWrap: 'wrap', marginTop: '12px'}}>
            <button className="btn" onClick={handleDownloadSVG}>Export SVG</button>
            <button className="btn btn-secondary" onClick={() => handleExportImage('png')}>Export PNG</button>
            <button className="btn btn-secondary" onClick={() => handleExportImage('jpg')}>Export JPG</button>
            <button className="btn btn-secondary" onClick={() => handleExportImage('pdf')}>Export PDF</button>
          </div>
        </div>
      </div>
    </div>
  )
}

export default App
