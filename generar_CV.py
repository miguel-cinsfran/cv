#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame,
                                NextPageTemplate, Paragraph, Spacer, Table,
                                TableStyle, KeepTogether)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY

# --- PALETA ---
COLOR_HEADER_BG = HexColor('#0F172A') # Slate 900
COLOR_ACCENT = HexColor('#14B8A6')    # Teal 500
COLOR_TEXT = HexColor('#334155')      # Slate 700
COLOR_CARD_BG = HexColor('#F8FAFC')   # Slate 50

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PHOTO_PATH = os.path.join(SCRIPT_DIR, "foto_carnet_2026.jpeg")

def draw_header(canvas, doc):
    """Header con foto circular a la derecha y contactos en dos líneas."""
    canvas.saveState()
    width, height = A4

    header_h = 1.5 * inch
    canvas.setFillColor(COLOR_HEADER_BG)
    canvas.rect(0, height - header_h, width, header_h, fill=1, stroke=0)

    margin_l = 0.5 * inch
    margin_r = 0.5 * inch

    # Foto circular (derecha)
    photo_size = 1.0 * inch
    photo_x = width - margin_r - photo_size
    photo_y = height - 0.3 * inch - photo_size
    cx = photo_x + photo_size / 2
    cy = photo_y + photo_size / 2
    radius = photo_size / 2

    if os.path.exists(PHOTO_PATH):
        canvas.saveState()
        clip = canvas.beginPath()
        clip.circle(cx, cy, radius)
        canvas.clipPath(clip, stroke=0, fill=0)
        photo = ImageReader(PHOTO_PATH)
        canvas.drawImage(photo, photo_x, photo_y, photo_size, photo_size,
                         preserveAspectRatio=True, anchor='c', mask='auto')
        canvas.restoreState()
        canvas.setStrokeColor(HexColor('#FFFFFF'))
        canvas.setLineWidth(1.5)
        canvas.circle(cx, cy, radius, fill=0, stroke=1)

    # Nombre
    canvas.setFillColor(HexColor('#FFFFFF'))
    canvas.setFont("Helvetica-Bold", 24)
    canvas.drawString(margin_l, height - 0.5 * inch, "MIGUEL ÁNGEL INSFRÁN")

    # Subtítulo
    canvas.setFillColor(COLOR_ACCENT)
    canvas.setFont("Helvetica-Bold", 11)
    canvas.drawString(margin_l, height - 0.72 * inch,
                      "ANALISTA DE SISTEMAS  |  ACCESIBILIDAD DIGITAL")

    # Separador (no llega hasta la foto)
    canvas.setStrokeColor(HexColor('#334155'))
    canvas.setLineWidth(1)
    sep_end = photo_x - 0.2 * inch
    canvas.line(margin_l, height - 0.86 * inch, sep_end, height - 0.86 * inch)

    # Contactos en dos líneas
    canvas.setFont("Helvetica", 9)
    canvas.setFillColor(HexColor('#E2E8F0'))
    canvas.drawString(margin_l, height - 1.06 * inch,
                      "miguelinsfranc@gmail.com   ·   +595 981 892292")
    canvas.drawString(margin_l, height - 1.27 * inch,
                      "github.com/miguel-cinsfran   ·   Asunción, Paraguay")

    canvas.restoreState()

def create_cv():
    filename = "CV_Miguel_Angel_Insfran_2026.pdf"
    
    # Configuración + Metadatos
    doc = BaseDocTemplate(
        filename,
        pagesize=A4,
        title="CV - Miguel Ángel Insfrán - Analista de Sistemas",
        author="Miguel Ángel Insfrán Caballero",
        subject="Desarrollo Full Stack & Consultoría de Accesibilidad",
        keywords="Python, SQL, PostgreSQL, SvelteKit, TypeScript, Tailwind, PWA, Capacitor, Dexie, IndexedDB, WCAG 2.2, WCAG2ICT, WAI-ARIA, NVDA, JAWS, TalkBack, Git, Scrum, Paraguay",
        creator="Python ReportLab",
        producer="ReportLab",
        lang="es"
    )

    # Ancho útil en A4 con márgenes de 0.5": 8.27" - 1" = 7.27".
    content_width = A4[0] - 1*inch

    # Pág. 1: el frame deja 1.6" arriba para el header dibujado en canvas (1.5" header + 0.1" aire).
    frame_first = Frame(
        0.5*inch, 0.5*inch,
        content_width, A4[1] - 1.6*inch - 0.5*inch,
        leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0
    )
    # Pág. 2+: margen superior normal, sin reserva para header.
    frame_later = Frame(
        0.5*inch, 0.5*inch,
        content_width, A4[1] - 0.5*inch - 0.5*inch,
        leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0
    )
    doc.addPageTemplates([
        PageTemplate(id='First', frames=frame_first, onPage=draw_header),
        PageTemplate(id='Later', frames=frame_later)
    ])

    story = [NextPageTemplate('Later')]
    styles = getSampleStyleSheet()
    
    # --- ESTILOS ---
    style_sec = ParagraphStyle(
        'Section', parent=styles['Heading1'], fontSize=12,
        textColor=COLOR_HEADER_BG, fontName='Helvetica-Bold',
        spaceBefore=4, spaceAfter=2, textTransform='uppercase',
        keepWithNext=0
    )

    style_norm = ParagraphStyle(
        'Normal', parent=styles['Normal'], fontSize=10,
        textColor=COLOR_TEXT, leading=12, alignment=TA_JUSTIFY
    )

    style_code = ParagraphStyle(
        'Code', parent=styles['Normal'], fontName='Courier',
        fontSize=9, textColor=COLOR_HEADER_BG, leading=11
    )
    
    style_job = ParagraphStyle(
        'Job', fontSize=11, textColor=COLOR_HEADER_BG, 
        fontName='Helvetica-Bold', spaceAfter=1
    )
    
    style_co = ParagraphStyle(
        'Company', fontSize=9, textColor=COLOR_ACCENT,
        fontName='Helvetica-Bold', spaceAfter=1
    )

    style_bul = ParagraphStyle(
        'Bullet', parent=style_norm, fontSize=9.5,
        leftIndent=10, bulletIndent=0, spaceAfter=2, leading=11.5
    )

    style_card_title = ParagraphStyle(
        'CardTitle', parent=style_job, fontSize=12, spaceAfter=2
    )

    def add_line(s_list):
        line = Table([['']], colWidths=[content_width], rowHeights=[2])
        line.setStyle(TableStyle([('LINEBELOW', (0,0), (-1,-1), 1.5, HexColor('#E2E8F0'))]))
        s_list.append(line)
        s_list.append(Spacer(1, 4))

    # 1. PERFIL — sin heading; el párrafo arranca directo después del header.
    # La negrita en la primera frase actúa como "etiqueta" implícita.
    story.append(Spacer(1, 4))
    txt_perfil = """<b>Analista de Sistemas en proceso de tesis.</b> En SENEPA trabajo con Python y SQL/PostgreSQL; en mis proyectos personales y en la tesis, con SvelteKit y TypeScript. Tengo discapacidad visual y uso un lector de pantalla a diario, lo que orienta mi trabajo hacia la accesibilidad: he auditado sitios bajo WCAG 2.2 y construyo interfaces que funcionan sin retroalimentación visual. Mi tesis es una <i>aplicación móvil de calistenia accesible</i> para personas con discapacidad visual."""
    story.append(Paragraph(txt_perfil, style_norm))
    story.append(Spacer(1, 0.12*inch))
    
    # 2. SKILLS
    story.append(Paragraph("STACK & HERRAMIENTAS", style_sec))
    add_line(story)
    
    col1 = [
        Paragraph("<b>DESARROLLO</b>", style_job),
        Paragraph("<font color='#14B8A6' size='8'>•</font> Python, SQL / PostgreSQL", style_code),
        Paragraph("<font color='#14B8A6' size='8'>•</font> SvelteKit + TypeScript, Tailwind", style_code),
        Paragraph("<font color='#14B8A6' size='8'>•</font> PWA, IndexedDB (Dexie), Capacitor", style_code),
        Paragraph("<font color='#14B8A6' size='8'>•</font> Git/GitHub", style_code),
    ]

    col2 = [
        Paragraph("<b>ACCESIBILIDAD & QA</b>", style_job),
        Paragraph("<font color='#14B8A6' size='8'>•</font> WCAG 2.2 / WCAG2ICT (AA)", style_code),
        Paragraph("<font color='#14B8A6' size='8'>•</font> WAI-ARIA & Semántica HTML", style_code),
        Paragraph("<font color='#14B8A6' size='8'>•</font> NVDA, JAWS, TalkBack", style_code),
        Paragraph("<font color='#14B8A6' size='8'>•</font> Auditoría Técnica", style_code),
    ]
    
    t_skills = Table([[col1, col2]], colWidths=[content_width/2, content_width/2])
    t_skills.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0)]))
    story.append(t_skills)
    story.append(Spacer(1, 0.08*inch))

    # Bloque ancho completo: IA & Desarrollo Asistido
    col_ia = [
        Paragraph("<b>IA &amp; DESARROLLO ASISTIDO</b>", style_job),
        Paragraph("<font color='#14B8A6' size='8'>•</font> Asistentes de código: Claude Code, GitHub Copilot, Codex, OpenCode-AI", style_code),
        Paragraph("<font color='#14B8A6' size='8'>•</font> Integración de APIs LLM externas y modelos locales (Ollama, LM Studio)", style_code),
    ]
    t_ia = Table([[col_ia]], colWidths=[content_width])
    t_ia.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(t_ia)
    story.append(Spacer(1, 0.12*inch))
    
    # 3. PROYECTO (Indivisible)
    story.append(Paragraph("PROYECTO DE TESIS", style_sec))
    story.append(Spacer(1, 4))
    
    card_data = [
        [Paragraph("Aplicación Móvil de Calistenia Accesible", style_card_title)],
        [[
            Paragraph("Aplicación para que personas con discapacidad visual entrenen calistenia desde casa, sin equipo especializado y sin retroalimentación visual. Toda la interfaz se navega con un lector de pantalla, los ejercicios se explican con referencias propioceptivas (el propio cuerpo como guía) y la vibración del dispositivo marca los tiempos.", style_norm),
            Spacer(1, 4),
            Paragraph("Las rutinas se generan a partir de un motor de reglas en archivos JSON, revisable por profesionales de la salud.", style_norm)
        ]]
    ]
    
    t_card = Table(card_data, colWidths=[content_width - 0.2*inch])
    t_card.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), COLOR_CARD_BG),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LINEBEFORE', (0,0), (0,-1), 4, COLOR_ACCENT),
    ]))
    
    story.append(KeepTogether(t_card))
    story.append(Spacer(1, 0.06*inch))
    
    # 4. EXPERIENCIA — el título de sección viaja junto con SARAKI para evitar
    # que quede como heading huérfano al final de la primera página.
    linea_trayec = Table([['']], colWidths=[content_width], rowHeights=[2])
    linea_trayec.setStyle(TableStyle([('LINEBELOW', (0,0), (-1,-1), 1.5, HexColor('#E2E8F0'))]))

    # SARAKI completo en un único KeepTogether: si no entra en pág. 1, todo el
    # bloque (incluyendo el header de la sección) se mueve a la pág. 2 limpio.
    bloque_saraki = [
        Paragraph("EXPERIENCIA", style_sec),
        linea_trayec,
        Spacer(1, 4),
        Paragraph("Consultor de Accesibilidad Web", style_job),
        Paragraph("Fundación SARAKI | 2023 - Presente", style_co),
        Paragraph("Auditorías de accesibilidad web a sitios de organizaciones derivadas por la fundación.", style_norm),
        Paragraph("• Audité sitios bajo WCAG 2.2 y entregué informes técnicos en PDF (10–15 páginas) con introducción a la norma, diagnóstico de los problemas detectados y la solución correspondiente para cada uno.", style_bul),
        Paragraph("• Cada informe cerraba con una sección de recomendaciones de implementación, con ejemplos de código en HTML, ARIA, JavaScript y CSS para el equipo de desarrollo del cliente.", style_bul),
    ]
    story.append(KeepTogether(bloque_saraki))
    story.append(Spacer(1, 0.10*inch))
    
    # SENEPA (Indivisible)
    b_senepa = [
        Paragraph("Analista Administrativo IT", style_job),
        Paragraph("SENEPA (Ministerio de Salud) | 2019 - Presente", style_co),
        Paragraph("Gestión de infraestructura y bases de datos del sistema nacional.", style_norm),
        Paragraph("• Mantengo bases de datos PostgreSQL y realizo consultas complejas sobre el sistema nacional SENEPAPP.", style_bul),
        Paragraph("• Elaboro pliegos técnicos para licitaciones de hardware y software.", style_bul),
    ]
    story.append(KeepTogether(b_senepa))
    
    # 5. EDUCACIÓN + IDIOMAS (dos columnas)
    # Líneas separadoras bajo headings, para mantener consistencia visual con
    # las secciones de pág 1 (PERFIL, STACK, PROYECTO, TRAYECTORIA).
    def col_line():
        ln = Table([['']], colWidths=[content_width/2 - 0.05*inch], rowHeights=[2])
        ln.setStyle(TableStyle([('LINEBELOW', (0,0), (-1,-1), 1.5, HexColor('#E2E8F0'))]))
        return ln

    story.append(Spacer(1, 5))

    c_edu = [
        Paragraph("EDUCACIÓN", style_sec),
        col_line(),
        Spacer(1, 4),
        Paragraph("Licenciatura en Análisis de Sistemas", style_job),
        Paragraph("Univ. Católica de Asunción | 2018 - Presente", style_co),
        Paragraph("• Beca Itaipú Binacional", style_bul),
        Spacer(1, 4),
        Paragraph("Bachillerato Científico", style_job),
        Paragraph("Colegio Santísimo Redentor | 2017", style_co),
    ]

    c_idiomas = [
        Paragraph("IDIOMAS", style_sec),
        col_line(),
        Spacer(1, 4),
        Paragraph("<b>Español:</b> Nativo", style_norm),
        Paragraph("<b>Inglés:</b> Técnico (Lectura)", style_norm),
    ]

    t_final = Table([[c_edu, c_idiomas]], colWidths=[content_width/2, content_width/2])
    t_final.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
    ]))

    story.append(t_final)
    
    # Generar
    doc.build(story)
    print(f"[OK] CV Generado: {filename}")

if __name__ == "__main__":
    create_cv()