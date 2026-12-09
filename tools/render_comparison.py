"""Optional authoring helper. Generated HTML is committed and served without a build."""

import argparse
from html import escape
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / '.agents/iterations/iteration-12/artifacts/comparison-data.json'
EVIDENCE = DATA.with_name('comparativa-frameworks-evidencias.md')
LABELS = {
    'es': {'D': 'Documentado', 'P': 'Parcial / condicionado', 'U': 'Evidencia insuficiente'},
    'en': {'D': 'Documented', 'P': 'Partial / conditional', 'U': 'Insufficient evidence'},
}
TEXT = {
    'es': {
        'route': 'es/comparacion.html', 'other': '../comparison.html', 'assets': '../assets/',
        'title': 'Comparación de frameworks de desarrollo con agentes de IA — Sencif',
        'description': 'Compara Sencif y seis herramientas de desarrollo con agentes de IA: 53 criterios, versiones revisadas, fuentes oficiales y filtros, sin puntuaciones globales.',
        'heading': 'Compara métodos. Comprueba la evidencia.',
        'lede': 'Siete propuestas para desarrollar software con agentes de IA. Explora sus mecanismos documentados, sus condiciones y lo que esta revisión no permite confirmar.',
        'eyebrow': 'Una comparación descriptiva', 'matrix': 'Explorar la matriz',
        'method': 'Método y límites', 'sources': 'Versiones y fuentes',
        'review': 'Revisión documental: 9 de diciembre de 2026. Son las versiones analizadas, no una afirmación de que sean las últimas disponibles.',
        'filters': 'Personaliza la comparación', 'frameworks': 'Frameworks', 'categories': 'Categorías',
        'differences': 'Mostrar solo diferencias de resultado', 'reset': 'Restablecer filtros',
        'count': '{rows} criterios · {frameworks} frameworks',
        'zero': 'Selecciona al menos un framework para consultar la matriz.',
        'no_rows': 'No hay criterios con estos filtros. Selecciona categorías o desactiva el filtro de diferencias.',
        'one': 'Con un solo framework se muestran sus características. El filtro de diferencias requiere al menos dos.',
        'noscript': 'La matriz completa está disponible. Activa JavaScript si quieres utilizar los filtros.',
        'scroll': 'Desplázate dentro del recuadro para consultar la matriz: los encabezados y la columna de criterios permanecen visibles. Usa las barras de desplazamiento, las flechas del teclado al enfocar el recuadro o desliza con el dedo en una pantalla táctil.',
        'caption': 'Resultados documentales por criterio y versión', 'criterion': 'Criterio y alcance',
        'source': 'Fuente oficial', 'inspected': 'Fuentes inspeccionadas', 'category': 'Categoría',
        'methodology': 'Qué significa cada resultado',
        'method_text': 'Las clasificaciones son valoraciones editoriales de documentación y código oficiales fijados a commits de las versiones indicadas. No hemos ejecutado estos siete frameworks en un experimento comparativo. «Documentado» describe una instrucción o mecanismo, sin garantizar que cualquier agente lo ejecute correctamente.',
        'legend_d': 'La fuente prescribe o describe el mecanismo dentro del alcance del criterio.',
        'legend_p': 'El mecanismo tiene un alcance distinto, es opcional, depende de configuración o requiere una integración. Lee la condición de la celda.',
        'legend_u': 'Las fuentes inspeccionadas no permiten concluir. No demuestra que la capacidad no exista; no se ha auditado todo el ecosistema.',
        'scope_text': 'Las filas de enfoque, unidad, instalación y licencia describen hechos o una clasificación editorial, sin asignar niveles de calidad. En las demás filas se comparan estados documentales. No hay puntuaciones ni clasificación global. Dos celdas con el mismo estado no se consideran diferentes solo porque cambie su explicación: consulta siempre sus condiciones.',
        'limits': 'Límites de esta revisión',
        'limits_text': 'Spec Kit se describe principalmente por su flujo SDD. BMAD cubre Core Tools y Method 7.2.1: TEA y BMad Loop se identifican como módulos separados, sin atribuirles una versión ni resultados propios. En AIUP se evalúa aiup-core 3.28.0; los plugins de construcción y Werkstatt se señalan como dependencias de integración y no como capacidades autónomas del núcleo. Spec-Driven Template se incluye como plantilla de proceso: su autor no lo presenta como un framework de aplicación.',
        'continuity': 'Los documentos persistentes permiten recuperar contexto; no prueban continuidad universal entre modelos ni recuperación de decisiones no registradas. Compatibilidad declarada no equivale a compatibilidad ensayada.',
        'update': 'Actualizar una versión requiere revisar las celdas afectadas y sus fuentes, además de su etiqueta. Cada fuente enlaza al commit consultado. El registro de investigación conserva una entrada por celda.',
        'record': 'Consultar el registro de evidencias', 'commit': 'Commit evaluado', 'version': 'Versión / referencia',
        'date': 'Fecha de revisión', 'release': 'Release o referencia confirmada',
        'all_sources': 'Documentos oficiales inspeccionados', 'back': 'Volver a la matriz',
    },
    'en': {
        'route': 'comparison.html', 'other': 'es/comparacion.html', 'assets': 'assets/',
        'title': 'Compare AI-agent software development frameworks — Sencif',
        'description': 'Compare Sencif and six AI-agent development tools across 53 criteria, with reviewed versions, official evidence and filters, without overall scores.',
        'heading': 'Compare methods. Check the evidence.',
        'lede': 'Seven approaches to developing software with AI agents. Explore their documented mechanisms, their conditions and what this review cannot establish.',
        'eyebrow': 'A descriptive comparison', 'matrix': 'Explore the matrix',
        'method': 'Method and limits', 'sources': 'Versions and sources',
        'review': 'Document review: 9 December 2026. These are the evaluated versions, not a claim that they are the latest available.',
        'filters': 'Customize the comparison', 'frameworks': 'Frameworks', 'categories': 'Categories',
        'differences': 'Show only differences in results', 'reset': 'Reset filters',
        'count': '{rows} criteria · {frameworks} frameworks',
        'zero': 'Select at least one framework to view the matrix.',
        'no_rows': 'No criteria match these filters. Select categories or turn off the differences filter.',
        'one': 'With one framework selected, its characteristics are shown. The differences filter requires at least two.',
        'noscript': 'The complete matrix is available. Enable JavaScript to use the filters.',
        'scroll': 'Scroll within the region to explore the matrix: framework headers and the criterion column stay visible. Use the scrollbars, arrow keys with the region focused, or swipe on a touch screen.',
        'caption': 'Documentary results by criterion and version', 'criterion': 'Criterion and scope',
        'source': 'Official source', 'inspected': 'Inspected sources', 'category': 'Category',
        'methodology': 'What each result means',
        'method_text': 'Classifications are editorial assessments of official documentation and code pinned to commits of the listed versions. We have not run these seven tools in a comparative experiment. “Documented” describes an instruction or mechanism without guaranteeing that every agent will execute it correctly.',
        'legend_d': 'The source prescribes or describes the mechanism within the criterion’s scope.',
        'legend_p': 'The mechanism has a different scope, is optional, depends on configuration or requires an integration. Read the cell’s condition.',
        'legend_u': 'The inspected sources do not support a conclusion. This does not establish that the capability is absent; the whole ecosystem has not been audited.',
        'scope_text': 'Focus, unit, installation and license rows describe facts or an editorial classification without assigning quality levels. Other rows compare documentary states. There are no scores or overall rankings. Cells with the same state do not count as different just because their explanations vary: always read their conditions.',
        'limits': 'Limits of this review',
        'limits_text': 'Spec Kit is described mainly through its SDD flow. BMAD covers Core Tools and Method 7.2.1: TEA and BMad Loop are identified as separate modules without evaluating their own versions or results. AIUP evaluates aiup-core 3.28.0; construction plugins and Werkstatt are identified as integration dependencies rather than standalone core capabilities. Spec-Driven Template is included as a process template: its author does not describe it as an application framework.',
        'continuity': 'Persistent documents support context recovery; they do not prove universal continuity across models or recovery of unrecorded decisions. Declared compatibility is distinct from tested compatibility.',
        'update': 'Updating a version requires reviewing affected cells and sources as well as its label. Each source links to the inspected commit. The research record retains an entry for each cell.',
        'record': 'Read the evidence record', 'commit': 'Evaluated commit', 'version': 'Version / reference',
        'date': 'Review date', 'release': 'Confirmed release or reference',
        'all_sources': 'Inspected official documents', 'back': 'Back to the matrix',
    },
}


def load_data(path=DATA):
    """Load and validate the reviewed dataset before changing generated files."""
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    frameworks = {f['id'] for f in data['frameworks']}
    categories = {c['id'] for c in data['categories']}
    assert len(frameworks) == len(data['frameworks'])
    assert len({c['id'] for c in data['criteria']}) == len(data['criteria'])
    for row in data['criteria']:
        assert row['category'] in categories and set(row['cells']) == frameworks
        for cell in row['cells'].values():
            assert cell['result'] and cell['sources']
            assert all(cell['note'][lang] for lang in ('es', 'en'))
            for source in cell['sources']:
                assert source in data['sources']
    for source in data['sources'].values():
        assert re.search(r'/blob/[0-9a-f]{40}/', source['url'])
    return data


def render_page(data, lang):
    """Return a complete static localized page using the existing site chrome."""
    t = TEXT[lang]
    e = escape
    template = (ROOT / ('docs/es/skills.html' if lang == 'es' else 'docs/skills.html')).read_text(encoding='utf-8')
    # Only use shared page chrome; the comparison content is entirely in this file.
    head, rest = template.split('  <main ', 1)
    footer = '  <footer ' + rest.split('  <footer ', 1)[1]
    head = re.sub(r'<title>.*?</title>', '<title>' + e(t['title']) + '</title>', head)
    head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + e(t['description']) + '">', head)
    head = head.replace('https://sencif.github.io/sencif-web/es/skills.html', 'https://sencif.github.io/sencif-web/es/comparacion.html')
    head = head.replace('https://sencif.github.io/sencif-web/skills.html', 'https://sencif.github.io/sencif-web/comparison.html')
    head = head.replace(' aria-current="page"', '')
    head = re.sub(r'(<span lang="(?:en|es)")>', r'\1 aria-current="page">', head)
    nav_name = 'Comparación' if lang == 'es' else 'Compare'
    nav_route = 'comparacion.html' if lang == 'es' else 'comparison.html'
    head = re.sub(r'(<a href="' + nav_route + r'")>', r'\1 aria-current="page">', head)
    head = head.replace('href="../skills.html" lang="en"', 'href="../comparison.html" lang="en"')
    head = head.replace('href="es/skills.html" lang="es"', 'href="es/comparacion.html" lang="es"')
    if nav_route not in head:
        raise ValueError('Integrate comparison navigation before rendering')
    head = head.replace('</head>', '  <link rel="stylesheet" href="' + t['assets'] + 'comparison.css">\n  <script src="' + t['assets'] + 'comparison.js" defer></script>\n</head>')
    out = [head, '<main id="main" class="guide-main comparison-page">',
           '<section class="guide-hero" id="top" aria-labelledby="guide-title"><div class="shell guide-hero-content">',
           '<p class="guide-eyebrow">' + e(t['eyebrow']) + '</p>',
           '<h1 id="guide-title">' + e(t['heading']) + '</h1>',
           '<p class="guide-lede">' + e(t['lede']) + '</p>',
           '<div class="guide-hero-actions"><a class="button button-primary" href="#matrix">' + e(t['matrix']) + '</a><a class="button button-secondary" href="#method">' + e(t['method']) + '</a></div>',
           '<p class="guide-reference">' + e(t['review']) + '</p></div></section>',
           '<section class="guide-section" id="matrix" aria-labelledby="matrix-title"><div class="comparison-matrix-shell">',
           '<h2 id="matrix-title">' + e(t['matrix']) + '</h2>',
           '<form class="comparison-filters" data-comparison-filters hidden>',
           '<h3>' + e(t['filters']) + '</h3>']
    for key in ('frameworks', 'categories'):
        out.append('<fieldset><legend>' + e(t[key]) + '</legend><div class="comparison-options">')
        for item in data[key]:
            label = item['name'] if key == 'frameworks' else item[lang]
            out.append('<label><input type="checkbox" name="' + key + '" value="' + item['id'] + '" checked> ' + e(label) + '</label>')
        out.append('</div></fieldset>')
    out += ['<div class="comparison-filter-actions"><label><input type="checkbox" name="differences"> ' + e(t['differences']) + '</label><button type="button" data-comparison-reset>' + e(t['reset']) + '</button></div>',
            '<p class="comparison-one" data-comparison-one hidden>' + e(t['one']) + '</p></form>',
            '<noscript><p class="guide-callout">' + e(t['noscript']) + '</p></noscript>',
            '<p class="comparison-key">' + ' · '.join(e(x) for x in LABELS[lang].values()) + ' · <a href="#method">' + e(t['method']) + '</a></p>',
            '<p role="status" aria-live="polite" data-comparison-status data-count="' + e(t['count']) + '" data-zero="' + e(t['zero']) + '" data-no-rows="' + e(t['no_rows']) + '">' + e(t['count'].format(rows=len(data['criteria']), frameworks=len(data['frameworks']))) + '</p>',
            '<p id="matrix-scroll-help">' + e(t['scroll']) + '</p>',
            '<div class="comparison-table-region" tabindex="0" role="region" aria-labelledby="matrix-title" aria-describedby="matrix-scroll-help" data-comparison-region>',
            '<table class="comparison-table" data-comparison-table><caption>' + e(t['caption']) + '</caption><thead><tr><th scope="col">' + e(t['criterion']) + '</th>']
    for f in data['frameworks']:
        out.append('<th scope="col" data-framework="' + f['id'] + '"><a href="#sources-' + f['id'] + '">' + e(f['name']) + '</a><span class="comparison-version">' + e(f['version']) + '</span></th>')
    out.append('</tr></thead>')
    for cat in data['categories']:
        out.append('<tbody data-category="' + cat['id'] + '">')
        for row in [r for r in data['criteria'] if r['category'] == cat['id']]:
            out.append('<tr data-criterion="' + row['id'] + '"><th scope="row" id="criterion-' + row['id'] + '"><span class="comparison-category">' + e(cat[lang]) + '</span>' + e(row['name'][lang]) + '<small>' + e(row['scope'][lang]) + '</small></th>')
            for f in data['frameworks']:
                cell = row['cells'][f['id']]
                result = cell['result']
                label = LABELS[lang].get(result, cell['note'][lang])
                out.append('<td data-framework="' + f['id'] + '" data-result="' + e(result) + '"><span class="comparison-result result-' + (result if result in LABELS[lang] else 'value') + '">' + e(label) + '</span>')
                if result in LABELS[lang]:
                    out.append('<p>' + e(cell['note'][lang]) + '</p>')
                if result == 'U':
                    out.append('<a class="comparison-source" href="#sources-' + f['id'] + '">' + e(t['inspected']) + '</a>')
                else:
                    for sid in cell['sources']:
                        out.append('<a class="comparison-source" href="' + e(data['sources'][sid]['url']) + '">' + e(t['source']) + '<span class="sr-only">: ' + e(f['name'] + ', ' + row['name'][lang]) + '</span></a>')
                out.append('</td>')
            out.append('</tr>')
        out.append('</tbody>')
    out += ['</table></div></div></section>',
            '<section class="guide-section guide-section-tinted" id="method" aria-labelledby="method-title"><div class="shell comparison-method">',
            '<h2 id="method-title">' + e(t['methodology']) + '</h2><p>' + e(t['method_text']) + '</p><dl class="comparison-legend">']
    for result, suffix in [('D', 'd'), ('P', 'p'), ('U', 'u')]:
        out.append('<div><dt>' + e(LABELS[lang][result]) + '</dt><dd>' + e(t['legend_' + suffix]) + '</dd></div>')
    out += ['</dl><p>' + e(t['scope_text']) + '</p><h3>' + e(t['limits']) + '</h3><p>' + e(t['limits_text']) + '</p><p>' + e(t['continuity']) + '</p><p>' + e(t['update']) + '</p>',
            '</div></section>',
            '<section class="guide-section" id="sources" aria-labelledby="sources-title"><div class="shell"><h2 id="sources-title">' + e(t['sources']) + '</h2><div class="comparison-sources">']
    for f in data['frameworks']:
        out.append('<article class="guide-reference-card" id="sources-' + f['id'] + '"><h3>' + e(f['name']) + '</h3><dl><dt>' + e(t['version']) + '</dt><dd>' + e(f['version']) + '</dd><dt>' + e(t['date']) + '</dt><dd><time datetime="' + f['reviewed'] + '">' + f['reviewed'] + '</time></dd><dt>' + e(t['commit']) + '</dt><dd><a href="https://github.com/' + f['repo'] + '/commit/' + f['commit'] + '"><code>' + f['commit'] + '</code></a></dd></dl><p><a href="' + e(f['release']) + '">' + e(t['release']) + '</a></p><details><summary>' + e(t['all_sources']) + '</summary><ul>')
        for source in data['sources'].values():
            if source['framework'] == f['id']:
                out.append('<li><a href="' + e(source['url']) + '"><code>' + e(source['path']) + '</code></a></li>')
        out.append('</ul></details></article>')
    out += ['</div><p><a href="#matrix">' + e(t['back']) + '</a></p></div></section></main>', footer]
    return '\n'.join(out)


def render_evidence(data):
    """Return one dated, source-linked research entry for every comparison cell."""
    out = ['# Evidencias — Comparación de frameworks', '',
           'Revisión: 2026-12-09. Registro de [T-001](../comparacion-frameworks.tasks.md#t-001), [UC-001](../comparacion-frameworks.plan.md#uc-001) y [REQ-013](../../../project-definition.md#req-013).', '',
           'Fuentes oficiales consultadas mediante el conector GitHub y fijadas a commits. Las cinco releases se confirmaron mediante `releases/tags/<tag>`; el commit de Spec-Driven Template se consultó directamente. El manifiesto de AIUP en el commit indicado confirma aiup-core 3.28.0. No se asigna versión a sus plugins opcionales.', '',
           'Las clasificaciones D/P/U son valoraciones documentales, no resultados empíricos ni afirmaciones de compatibilidad ensayada. D = mecanismo documentado; P = alcance parcial, opcional o condicionado; U = evidencia insuficiente en el conjunto inspeccionado, sin deducir ausencia. Los demás resultados son descriptores del enfoque, unidad, instalación o licencia. No hay puntuaciones.', '',
           'La referencia preliminar se revisó en sus 53 filas. Se conserva la incertidumbre: no se acredita un diagrama de casos de uso ni un modelo de datos específico de Sencif 1.0.0 con las fuentes inspeccionadas. En BMAD 7.2.1 la consulta `tickets.py trace` y la auditoría de matriz forman parte del método: no se atribuyen exclusivamente a TEA. En Spec Kit las pruebas son opcionales en la plantilla de tareas; su constitución interna de desarrollo no se usa como obligación de los proyectos adoptantes.', '',
           'Actualizar: editar comparison-data.json después de revisar las fuentes; ejecutar `py -3 tools/render_comparison.py`; validar SEO y navegador. El helper es opcional para autoría: el sitio publicado sirve HTML ya generado sin ejecutar Python ni un pipeline de compilación. Se añaden frameworks a frameworks y sus celdas; se añaden criterios a criteria; se preservan IDs, fechas y referencias previas en Git.', '',
           '## Referencias confirmadas', '', '| Framework | Versión / referencia | Commit exacto | Consulta | Confirmación |', '|---|---|---|---|---|']
    for f in data['frameworks']:
        out.append('| ' + f['name'] + ' | ' + f['version'] + ' | `' + f['commit'] + '` | ' + f['reviewed'] + ' | [Referencia oficial](' + f['release'] + ') |')
    for cat in data['categories']:
        out += ['', '## ' + cat['es']]
        for row in [r for r in data['criteria'] if r['category'] == cat['id']]:
            out += ['', '<a id="' + row['id'] + '"></a>', '### ' + row['name']['es'], '',
                    '**Alcance:** ' + row['scope']['es'], '',
                    '| Framework | Versión / commit | Resultado | Justificación y límites | Fuentes oficiales de la referencia | Consulta |',
                    '|---|---|---|---|---|---|']
            for f in data['frameworks']:
                cell = row['cells'][f['id']]
                sources = '; '.join('[' + data['sources'][s]['path'] + '](' + data['sources'][s]['url'] + ')' for s in cell['sources'])
                note = cell['note']['es']
                if cell['result'] == 'U':
                    note += ' Inspección acotada; no demuestra inexistencia.'
                elif cell['result'] in ('D', 'P'):
                    note += ' Valoración documental; sin ensayo de ejecución de este framework.'
                out.append('| ' + f['name'] + ' | ' + f['version'] + ' / `' + f['commit'][:7] + '` | ' + LABELS['es'].get(cell['result'], cell['result']) + ' | ' + note + ' | ' + sources + ' | ' + f['reviewed'] + ' |')
    out += ['', '## Inventario de fuentes inspeccionadas', '', 'Cada URL incluye el commit evaluado; el SHA del blob permite identificar el archivo consultado. Las ramas principales solo se usaron para resolver el commit de AIUP antes de leer su manifiesto.', '', '| Framework | Archivo oficial | SHA del blob | Consulta |', '|---|---|---|---|']
    for source in data['sources'].values():
        out.append('| ' + source['framework'] + ' | [' + source['path'] + '](' + source['url'] + ') | `' + source['blob'] + '` | ' + source['consulted'] + ' |')
    return '\n'.join(out) + '\n'


def main():
    """Write reviewed static pages and their evidence record, or check reproducibility."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    data = load_data()
    outputs = {ROOT / 'docs' / TEXT[lang]['route']: render_page(data, lang) for lang in ('en', 'es')}
    outputs[EVIDENCE] = render_evidence(data)
    for path, content in outputs.items():
        if args.check:
            if not path.exists() or path.read_text(encoding='utf-8') != content:
                raise SystemExit('Desactualizado: ' + str(path))
        else:
            path.write_text(content, encoding='utf-8')
    print('Comparacion: 2 paginas y registro por celda coherentes.')


if __name__ == '__main__':
    main()
