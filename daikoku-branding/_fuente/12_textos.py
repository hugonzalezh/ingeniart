"""Tokens de color, guía para IA, LEEME y .gitignore."""
from marca import *
p={'negro':N,'washi':WA,'oro':O,'oro-viejo':OV,'bermellon':BE,'carbon':K,'blanco':B,'texto-secundario':C['texto']}
slug=lambda s:s.lower().translate(str.maketrans('áéíóú','aeiou'))
css=':root{\n'+''.join(f'  --dk-{a}: {b};\n' for a,b in p.items())+''.join(f'  --dk-nicho-{slug(n)}: {a};\n  --dk-nicho-{slug(n)}-2: {b};\n' for n,(a,b) in NICHOS.items())+"  --dk-titulo: 'Inter Tight', Arial, sans-serif; /* 600, -0.02em, 0.96 */\n  --dk-texto: 'Inter', Arial, sans-serif; /* 400, 0, 1.32 */\n}\n"
os.makedirs(RAIZ+'/05_recursos/paleta',exist_ok=True); escribir('05_recursos/paleta/daikoku_tokens.css',css)
escribir('05_recursos/paleta/daikoku_paleta.gpl','GIMP Palette\nName: Daikoku\nColumns: 4\n#\n'+''.join(f'{int(b[1:3],16):3d} {int(b[3:5],16):3d} {int(b[5:],16):3d} {a}\n' for a,b in list(p.items())+[x for n,(a,b) in NICHOS.items() for x in((n,a),(n+' 2',b))]))
escribir('12_guia-para-ia.md',f"""# Daikoku Agency: guía para IA

Pégala al inicio de cualquier chat donde pidas una pieza.

**Marca:** agencia de marketing, publicidad y negocios en Portoviejo, Ecuador. Lema: «La fortuna se trabaja.» Una sola empresa por nicho en cada ciudad.
**Público:** empresas medianas de Portoviejo y Manabí.
**Tono:** cercano y seguro, de tú, frases cortas, ejemplos en lugar de adjetivos.

**Color:** negro {N} 60 %, washi {WA} con blanco 30 %, oro {O} 10 %. Sobre fondo claro el oro pasa a oro viejo {OV}. Bermellón {BE} solo en el sello y en llamadas a la acción. Una sola cosa en oro por pieza.
**Letra:** Inter Tight SemiBold en titulares (interletra −2 %), Inter en texto. Nunca todo en mayúsculas.
**Composición:** cada pieza se ordena con el corte del signo: bloques rectos separados por un canal del 12,4 %. La cima dorada sube desde abajo. Margen de 72 px en 1080.
**Barra de avance:** línea dorada al pie en carruseles, videos y presentaciones.
**Logo:** se usa el archivo. No se redibuja ni se escribe con una fuente. «Agency» lleva el color de la cima. Esquinas con punta.

**Nunca:** personajes, mascotas, dioses ni estatuas; lima, violeta o lila de marca; esquinas redondeadas en el logo; patrón detrás del logo; degradados, brillos o sombras; datos, testimonios o precios inventados. Lo que falte se escribe entre corchetes.

**Nichos** (principal / secundario; la cima sigue dorada): """+'; '.join(f'{n} {a} / {b}' for n,(a,b) in NICHOS.items())+".\n")
escribir('LEEME.md',"""# Daikoku Agency, branding completo

Empieza por `03_manual`. Versión 1.0, 26 de diciembre de 2026.

| Carpeta | Qué hay |
|---|---|
| 01_estrategia | Estrategia de marca y plan de lanzamiento (Word). Solo en el ZIP |
| 02_logo | Seis versiones en SVG, PDF CMYK y PNG; avatar y favicon |
| 03_manual | Manual de marca, 46 páginas |
| 04_tipografia | Inter Tight e Inter, con licencia libre |
| 05_recursos | Paleta, 16 íconos, seigaiha y sello |
| 06_papeleria | Tarjeta, hoja, sobre, carpeta, certificado, credencial, firma de correo; también valla, lona, rótulo, letrero, bolsa, camiseta y tapa de caja. `imprenta` va a producción, `editable-svg` es para modificar |
| 07_redes | 36 posts con sus textos, 3 carruseles, 8 historias, portadas, destacadas y 2 anuncios |
| 08_nichos | Logo de los seis nichos |
| 09_ventas | Presentación, cotización Prosperidad y plantillas. Solo en el ZIP |
| 10_video | Logo animado, cierre, rótulo, transición y firma sonora |
| 11_maquetas | Maquetas 3D |
| 12_guia-para-ia.md | Reglas para pedir piezas a una IA |

Instala las fuentes antes de abrir la presentación o los Word.

## Falta por completar

- WhatsApp, correo, Instagram, web y dirección: están entre corchetes.
- Búsqueda de nombre y símbolo en SENADI.
- Prueba de color de oro, bermellón y nichos.
- Validar con la imprenta los troqueles y las medidas de caja.
- Cambiar las maquetas 3D por fotos reales.
""")
open(RAIZ+'/.gitignore','w').write('_fuente/tmp/\n__pycache__/\n# datos internos: el repositorio es público\n01_estrategia/\n09_ventas/\n_fuente/11_ventas.py\n')
