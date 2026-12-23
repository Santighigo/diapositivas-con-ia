# Diapositivas con IA que no parecen hechas con IA

**Qué es:** una skill para Claude. Una skill es un documento con instrucciones que la IA lee antes de trabajar. Esta le enseña a diseñar presentaciones con tu marca, a partir de referencias que te gusten, en lugar de devolverte la de siempre: título, tres viñetas y un ícono.

**Qué te entrega:** la presentación en HTML, que se abre en cualquier navegador y se pasa con las flechas, y un PDF para mandar.

![Seis diapositivas de ejemplo](ejemplo/ejemplo.png)

*El ejemplo sigue las reglas de esta skill. Podés ver el [PDF](ejemplo/ejemplo.pdf) o el [HTML](ejemplo/ejemplo.html).*

---

## Instalarla en Claude

1. Descargá [`diapositivas-con-diseno.zip`](https://github.com/Santighigo/diapositivas-con-ia/raw/main/diapositivas-con-diseno.zip). No lo descomprimas.
2. En Claude, entrá a **Configuración → Capacidades** y activá la ejecución de código y creación de archivos.
3. Buscá la sección **Skills** (según tu versión, está en **Personalizar** o en **Plugins**), tocá **Agregar** y subí el `.zip`.

Si algún botón cambió de lugar, la [ayuda oficial de Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) está actualizada.

**Con Claude Code:** copiá la carpeta `skill/diapositivas-con-diseno` adentro de `~/.claude/skills/`.

**Con ChatGPT u otra IA:** pegale el link de esta página y el mensaje de abajo. Si no puede abrir links, subile los archivos de la carpeta `skill`.

```text
Leé las instrucciones de este repositorio y usalas para diseñar mi presentación: https://github.com/Santighigo/diapositivas-con-ia
```

---

## Usarla

1. **Juntá 2 o 3 referencias.** Buscá en Pinterest o Behance "presentation design" y guardá las que te gusten. Es el paso que más cambia el resultado.
2. **Completá tu marca una sola vez** en [`marca.md`](skill/diapositivas-con-diseno/marca.md): colores, tipografías, logo y lo que nunca querés ver. Guardalo y adjuntalo cada vez.
3. **Pedísela así,** con las referencias, tu marca y el contenido adjuntos:

```text
Armame una presentación con la skill de diapositivas con diseño.

Para qué es: [propuesta para un cliente / clase / informe]
Quién la va a ver: [...]
Cómo se usa: [la presento en vivo / la mando en PDF]
Qué tiene que pasar después: [que aprueben la propuesta, que se anoten...]

Te adjunto el contenido, mi marca y mis referencias.
Mostrame primero el guion y una sola diapositiva de muestra.
```

4. **Corregí la muestra antes de seguir.** Decile qué dejarías y qué cambiarías, y recién ahí que haga el resto.
5. **Revisá los números.** La IA se puede equivocar, y la presentación lleva tu nombre.

---

## Qué hay adentro

| Archivo | Para qué sirve |
|---|---|
| [`SKILL.md`](skill/diapositivas-con-diseno/SKILL.md) | El proceso completo, las reglas de diseño y lo que delata a la IA |
| [`references/composiciones.md`](skill/diapositivas-con-diseno/references/composiciones.md) | Once formas de componer una diapositiva y cuándo usar cada una |
| [`marca.md`](skill/diapositivas-con-diseno/marca.md) | La plantilla para cargar tu marca |
| [`assets/plantilla.html`](skill/diapositivas-con-diseno/assets/plantilla.html) | La base técnica, sin diseño |
| [`scripts/exportar.py`](skill/diapositivas-con-diseno/scripts/exportar.py) | Saca el PDF y las imágenes, y avisa si hay texto cortado, chico o de más. Necesita Python y Google Chrome |

---

## Otras skills de diseño que recomiendo

No están incluidas acá: bajalas de sus autores.

- [impeccable](https://github.com/pbakaus/impeccable), de pbakaus: para pulir jerarquía, espacios y detalles.
- [taste-skill](https://github.com/Leonxlnx/taste-skill), de Leonxlnx: para que la IA salga del diseño genérico.
- [skills de Anthropic](https://github.com/anthropics/skills): las oficiales, incluida `frontend-design`.

Y si lo que querés diseñar es una web, este es mi sistema: [web-design-system](https://github.com/Santighigo/web-design-system).

---

Hecho por [Santino Ghigo](https://www.instagram.com/santinoghigo/). Licencia MIT: usala, cambiala y compartila.
