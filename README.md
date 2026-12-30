# system-ready.github.io

Página de inicio de la serie System-Ready: https://system-ready.github.io/

## Actualizar

`python3 generar.py` regenera `index.html` y `libros/*.html`. Los textos salen de
`frontmatter/titulos-publicados.tex`: el español, de *Lagrimas_en_la_lluvia*; el
inglés, de *The_Creator_and_the_Creature*. Esos repositorios tienen que estar
clonados junto a este.

## Al publicar una edición inglesa

Las fichas inglesas de los cuatro libros ya están escritas. Cuando un libro esté
traducido:

1. Crear su repositorio a partir del español, con la rotulación inglesa de
   `config/estilo.sty`, `babel` en inglés, `frontmatter/titulos-publicados.tex` y
   `images/qr-amazon-autor.png` de *The_Creator_and_the_Creature*. Conservar las
   macros propias del libro que no estén en ese `estilo.sty`.
2. Quitar el libro de `EN_PENDIENTE` en `generar.py`, poner su enlace en `AMAZON`
   si lo hay y ejecutar el guion.
3. Añadir la línea «🇬🇧 English» en `profile/README.md` del repositorio `.github`.

© 2026 Ginés Carrascal de las Heras.
