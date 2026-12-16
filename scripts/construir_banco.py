"""Construye y valida el banco maestro de 30 dias (60 problemas reales de la OMM).

Todos los problemas provienen de https://www.ommenlinea.org/material-de-entrenamiento/introductorio/
(Examenes Canguro Matematico Nivel Escolar/Benjamin y Examenes Eliminatorios OMM).
"""
import json
import os

os.makedirs("banco_problemas", exist_ok=True)

DIAS = [
    # ===================== SEMANA 1: ARRANQUE AMIGABLE Y VISUAL =====================
    {
        "dia": 1,
        "semana": 1,
        "tema_semana": "Arranque amigable",
        "facil": {
            "id": "D01-F",
            "nivel": "Calentamiento",
            "area": "Aritmética",
            "titulo": "Reparto justo entre hermanas",
            "fuente": "Canguro Matemático 2017 · Nivel Escolar #9",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Marcela tiene $20 y cada una de sus 4 hermanas tiene $10.\n\n"
                "¿Cuántos pesos tiene que darle Marcela a cada una de sus hermanas "
                "para que todas tengan la misma cantidad?"
            ),
            "pista_papas": "Pregúntale: ¿cuántos pesos 'de más' tiene Marcela respecto a sus hermanas, y entre cuántas personas (¡contando a Marcela!) hay que repartir ese sobrante?",
            "respuesta": "$2 a cada hermana",
            "solucion": (
                "Marcela tiene $10 más que cada una de sus hermanas.\n\n"
                "Si repartimos esos $10 extras en partes iguales entre las 5 hermanas "
                "(Marcela + 4 hermanas), tocan $10 ÷ 5 = $2 para cada una.\n\n"
                "Comprobación: cada hermana queda con $10 + $2 = $12, "
                "y Marcela con $20 − $8 = $12."
            ),
            "idea_clave": "En vez de sumar todo, a veces es más rápido repartir solo la diferencia.",
        },
        "reto": {
            "id": "D01-R",
            "nivel": "Reto",
            "area": "Geometría",
            "titulo": "Nueve rectángulos iguales",
            "fuente": "Canguro Matemático 2018 · Nivel Escolar #8",
            "requiere_figura": True,
            "figura_problema": "d01_reto_prob.png",
            "figura_solucion": "d01_reto_sol.png",
            "enunciado": (
                "Marisol formó este rectángulo grande usando 9 rectángulos pequeños idénticos.\n\n"
                "Si el lado largo de cada rectángulo pequeño mide 10 cm, "
                "¿cuál es el perímetro del rectángulo grande?"
            ),
            "pista_papas": "Invítalo a comparar el ancho de arriba (2 lados largos) con la fila del medio (5 lados cortos).",
            "respuesta": "76 cm",
            "solucion": (
                "1) Arriba caben 2 lados largos, así que el ancho total mide 2 × 10 = 20 cm.\n"
                "2) En la fila de en medio caben 5 lados cortos en esos mismos 20 cm, "
                "así que cada lado corto mide 20 ÷ 5 = 4 cm.\n"
                "3) La altura total es 4 + 10 + 4 = 18 cm.\n"
                "4) Perímetro = 20 + 20 + 18 + 18 = 76 cm."
            ),
            "idea_clave": "Compara dos formas distintas de medir el mismo lado para descubrir medidas ocultas.",
        },
    },
    {
        "dia": 2,
        "semana": 1,
        "tema_semana": "Arranque amigable",
        "facil": {
            "id": "D02-F",
            "nivel": "Calentamiento",
            "area": "Geometría",
            "titulo": "Dos triángulos, mismo contorno",
            "fuente": "Canguro Matemático 2018 · Nivel Benjamín #1",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Los lados de un triángulo miden 6 cm, 10 cm y 11 cm.\n\n"
                "Se dibuja otro triángulo con sus tres lados iguales (equilátero) "
                "que tiene exactamente el mismo perímetro. ¿Cuánto mide cada lado?"
            ),
            "pista_papas": "Imagina que es un alambre de 6 + 10 + 11 cm que desdoblas y vuelves a doblar en 3 partes iguales.",
            "respuesta": "9 cm",
            "solucion": (
                "1) El perímetro del primer triángulo es 6 + 10 + 11 = 27 cm.\n"
                "2) Como el segundo triángulo tiene sus 3 lados iguales y el mismo perímetro, "
                "dividimos 27 ÷ 3 = 9 cm."
            ),
            "idea_clave": "Cambiar la forma no cambia el largo total del contorno.",
        },
        "reto": {
            "id": "D02-R",
            "nivel": "Reto",
            "area": "Combinatoria",
            "titulo": "La regla de la fiesta",
            "fuente": "Eliminatorio Estatal OMM 2015 · Problema #12",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "En mi fiesta no hay dos mujeres nacidas en el mismo mes, ni dos hombres "
                "nacidos el mismo día de la semana.\n\n"
                "Si llegara una persona más (hombre o mujer), se rompería la regla. "
                "¿Cuántas personas hay en mi fiesta?"
            ),
            "pista_papas": "Pregúntale: si llegara una mujer más y a fuerza repitiera mes, ¿cuántos meses distintos ya tienen que estar ocupados?",
            "respuesta": "19 personas",
            "solucion": (
                "• Si llegara una mujer más, seguro repetiría mes: eso significa que ya están "
                "los 12 meses ocupados → hay 12 mujeres.\n"
                "• Si llegara un hombre más, seguro repetiría día de la semana: ya están "
                "los 7 días ocupados → hay 7 hombres.\n"
                "• En total hay 12 + 7 = 19 personas."
            ),
            "idea_clave": "Si agregar uno más garantiza repetición, es porque ya están llenos todos los 'espacios' disponibles.",
        },
    },
    {
        "dia": 3,
        "semana": 1,
        "tema_semana": "Arranque amigable",
        "facil": {
            "id": "D03-F",
            "nivel": "Calentamiento",
            "area": "Álgebra",
            "titulo": "Los dardos de Diana",
            "fuente": "Canguro Matemático 2018 · Nivel Escolar #3",
            "requiere_figura": True,
            "figura_problema": "d03_facil_prob.png",
            "figura_solucion": "d03_facil_sol.png",
            "enunciado": (
                "Diana lanzó 3 dardos en tres rondas.\n\n"
                "En la 1ª ronda sacó 6 puntos y en la 2ª sacó 8 puntos. "
                "¿Cuántos puntos obtuvo en la 3ª ronda?"
            ),
            "pista_papas": "Empiecen por la 1ª ronda: como los 3 dardos cayeron en la misma zona, ¿cuánto vale cada uno?",
            "respuesta": "12 puntos",
            "solucion": (
                "1) En la 1ª ronda, 3 dardos en el anillo claro dan 6 puntos → cada dardo ahí vale 2.\n"
                "2) En la 2ª ronda, 2 dardos afuera (4 pts) + 1 al centro = 8 puntos → el centro vale 4.\n"
                "3) En la 3ª ronda, los 3 dardos caen al centro: 3 × 4 = 12 puntos."
            ),
            "idea_clave": "Cuando todas las piezas son iguales en una pista, despeja su valor primero y úsalo en la siguiente.",
        },
        "reto": {
            "id": "D03-R",
            "nivel": "Reto",
            "area": "Números",
            "titulo": "Calcomanías en la multiplicación",
            "fuente": "Canguro Matemático 2018 · Nivel Escolar #10",
            "requiere_figura": True,
            "figura_problema": "d03_reto_prob.png",
            "figura_solucion": "d03_reto_sol.png",
            "enunciado": (
                "Mónica hizo correctamente esta multiplicación de dos números de dos dígitos, "
                "pero tapó tres dígitos con estrellas.\n\n"
                "¿Cuál es la suma de los tres dígitos tapados?"
            ),
            "pista_papas": "Fíjense primero en las unidades: 3 por qué dígito termina en 2.",
            "respuesta": "6",
            "solucion": (
                "1) Las unidades cumplen: 3 × ★ termina en 2. El único dígito posible es 4 (3 × 4 = 12).\n"
                "2) Así, el segundo número es 24. Ahora buscamos ★3 × 24 = 3★2.\n"
                "3) Probando el primer dígito: 13 × 24 = 312 (con 23 × 24 = 552 ya se pasa).\n"
                "4) Los dígitos tapados son 1, 4 y 1 → su suma es 1 + 4 + 1 = 6."
            ),
            "idea_clave": "En acertijos de multiplicaciones, empieza siempre mirando la última cifra (las unidades).",
        },
    },
    {
        "dia": 4,
        "semana": 1,
        "tema_semana": "Arranque amigable",
        "facil": {
            "id": "D04-F",
            "nivel": "Calentamiento",
            "area": "Números",
            "titulo": "Tres números que suman 7",
            "fuente": "Canguro Matemático 2017 · Nivel Escolar #11",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "La suma de tres números enteros positivos distintos (mayores que cero) es 7.\n\n"
                "¿Cuál es el resultado de multiplicar esos tres números?"
            ),
            "pista_papas": "Dile que pruebe con los números más pequeños posibles (1, 2, 3...) sin repetir ninguno.",
            "respuesta": "8",
            "solucion": (
                "Si los tres números son enteros positivos distintos, los más chicos posibles son 1, 2 y 3 (suman 6).\n\n"
                "Para llegar a 7, solo podemos subir en 1 al mayor: 1, 2 y 4.\n"
                "(Si subimos 1 o 2, se repetiría un número.)\n\n"
                "Su multiplicación es 1 × 2 × 4 = 8."
            ),
            "idea_clave": "Probar primero los casos más pequeños ayuda a ver rápido si existe una sola solución.",
        },
        "reto": {
            "id": "D04-R",
            "nivel": "Reto",
            "area": "Aritmética",
            "titulo": "Armando 300 llaveros",
            "fuente": "Canguro Matemático 2018 · Nivel Escolar #11",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Para armar 300 llaveros trabajan 4 personas durante 9 horas.\n\n"
                "¿En cuánto tiempo arman los mismos 300 llaveros 6 personas trabajando al mismo ritmo?"
            ),
            "pista_papas": "Cuidado con la trampa: si hay MÁS personas, ¿tardan más tiempo o menos tiempo? Calcula primero cuántas horas tardaría 1 sola persona.",
            "respuesta": "6 horas",
            "solucion": (
                "1) 4 personas durante 9 horas equivalen a 4 × 9 = 36 horas de trabajo de una sola persona.\n"
                "2) Si ahora ese mismo trabajo se reparte entre 6 personas, cada una trabaja:\n"
                "36 ÷ 6 = 6 horas.\n\n"
                "(Nota: ni siquiera necesitamos usar el número 300.)"
            ),
            "idea_clave": "Convertir el trabajo total a 'horas de 1 persona' evita confundir reglas de tres.",
        },
    },
    {
        "dia": 5,
        "semana": 1,
        "tema_semana": "Arranque amigable",
        "facil": {
            "id": "D05-F",
            "nivel": "Calentamiento",
            "area": "Combinatoria",
            "titulo": "Los 4 juguetes de Pepe",
            "fuente": "Canguro Matemático 2015 · Nivel Benjamín #2",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Pepe quiere acomodar en fila 4 juguetes: un carro, un muñeco, una pelota y un barco.\n\n"
                "Tanto el barco como el muñeco deben quedar junto al carro. "
                "¿De cuántas maneras puede acomodarlos?"
            ),
            "pista_papas": "Pueden usar 4 objetos reales de la mesa (una cuchara, un vaso, una tapa y una moneda) y contar todas las filas válidas.",
            "respuesta": "4 maneras",
            "solucion": (
                "Como el barco y el muñeco deben tocar al carro, el carro va en medio de ellos dos. Hay 2 bloques posibles:\n"
                "• [Barco - Carro - Muñeco]\n"
                "• [Muñeco - Carro - Barco]\n\n"
                "En cada caso, la pelota puede ir al inicio o al final (2 lugares).\n"
                "Total: 2 × 2 = 4 maneras."
            ),
            "idea_clave": "Cuando varios elementos deben ir juntos, agrúpalos como si fueran un solo bloque.",
        },
        "reto": {
            "id": "D05-R",
            "nivel": "Reto",
            "area": "Geometría",
            "titulo": "Dos triángulos en el rectángulo",
            "fuente": "Canguro Matemático 2018 · Nivel Benjamín #5",
            "requiere_figura": True,
            "figura_problema": "d05_reto_prob.png",
            "figura_solucion": "d05_reto_sol.png",
            "enunciado": (
                "Dentro de un rectángulo se trazó una línea paralela a la base y se "
                "formaron dos triángulos sombreados.\n\n"
                "Si sus áreas juntas suman 10 cm², ¿cuál es el área de todo el rectángulo?"
            ),
            "pista_papas": "Pídele trazar una línea vertical que pase por el pico del triángulo de arriba y otra por el pico del triángulo de abajo.",
            "respuesta": "20 cm²",
            "solucion": (
                "La línea horizontal divide al rectángulo en dos bandas: una arriba y otra abajo.\n\n"
                "• En la banda de arriba, el triángulo sombreado ocupa exactamente la mitad del área.\n"
                "• En la banda de abajo, el triángulo sombreado también ocupa exactamente la mitad.\n\n"
                "Por eso, juntos son la mitad del rectángulo: 10 × 2 = 20 cm²."
            ),
            "idea_clave": "Todo triángulo apoyado en un lado de un rectángulo y con su punta en el lado opuesto mide exactamente la mitad del rectángulo.",
        },
    },
    {
        "dia": 6,
        "semana": 1,
        "tema_semana": "Arranque amigable",
        "facil": {
            "id": "D06-F",
            "nivel": "Calentamiento",
            "area": "Aritmética",
            "titulo": "El cruce de tres casas",
            "fuente": "Canguro Matemático 2018 · Nivel Escolar #5",
            "requiere_figura": True,
            "figura_problema": "d06_facil_prob.png",
            "figura_solucion": "d06_facil_sol.png",
            "enunciado": (
                "El camino de casa de Ana a la de Mari mide 16 km, y de Mari a Juan mide 20 km.\n\n"
                "Del cruce a la casa de Mari hay 9 km. ¿Cuánto mide el camino de Ana a Juan?"
            ),
            "pista_papas": "Pongan el dedo en el cruce: si del cruce a Mari hay 9 km, ¿cuánto mide cada uno de los otros dos tramos?",
            "respuesta": "18 km",
            "solucion": (
                "1) De Ana al cruce: 16 − 9 = 7 km.\n"
                "2) De Juan al cruce: 20 − 9 = 11 km.\n"
                "3) Entonces, de Ana a Juan (pasando por el cruce) hay:\n"
                "7 + 11 = 18 km."
            ),
            "idea_clave": "Partir un recorrido largo en tramos desde el punto común vuelve todo inmediato.",
        },
        "reto": {
            "id": "D06-R",
            "nivel": "Reto",
            "area": "Álgebra",
            "titulo": "La suma escondida del 3×3",
            "fuente": "Canguro Matemático 2018 · Nivel Benjamín #7",
            "requiere_figura": True,
            "figura_problema": "d06_reto_prob.png",
            "figura_solucion": "d06_reto_sol.png",
            "enunciado": (
                "Víctor escribió los números del 1 al 9 (uno en cada cuadrito) y sumó "
                "cada una de las 3 filas y las 3 columnas.\n\n"
                "Cinco de sus 6 resultados fueron 13, 14, 15, 16 y 17. ¿Cuál fue el sexto resultado?"
            ),
            "pista_papas": "No hace falta adivinar dónde va cada número: pregúntale cuánto suman los números del 1 al 9, y cuántas veces se cuenta cada cuadrito al sumar filas + columnas.",
            "respuesta": "15",
            "solucion": (
                "1) Los números del 1 al 9 suman 1+2+3+4+5+6+7+8+9 = 45.\n"
                "2) Las 3 filas suman 45 y las 3 columnas también suman 45 → las 6 sumas juntas dan 90.\n"
                "3) Las 5 sumas conocidas suman 13 + 14 + 15 + 16 + 17 = 75.\n"
                "4) La sexta suma es 90 − 75 = 15."
            ),
            "idea_clave": "Mirar la suma total permite resolver problemas sin saber cómo está acomodado cada dato.",
        },
    },
    {
        "dia": 7,
        "semana": 1,
        "tema_semana": "Arranque amigable",
        "facil": {
            "id": "D07-F",
            "nivel": "Calentamiento",
            "area": "Geometría",
            "titulo": "Escalera de 6 cuadritos",
            "fuente": "Canguro Matemático 2015 · Nivel Benjamín #6",
            "requiere_figura": True,
            "figura_problema": "d07_facil_prob.png",
            "figura_solucion": "d07_facil_sol.png",
            "enunciado": (
                "Esta figura está formada por 6 cuadrados iguales de lado 1 cm.\n\n"
                "¿Cuál es el perímetro (el contorno exterior) de toda la figura?"
            ),
            "pista_papas": "Además de contar orilla por orilla, pregunta: ¿cuántos pedacitos ven hacia arriba, abajo, izquierda y derecha?",
            "respuesta": "12 cm",
            "solucion": (
                "Podemos contar por direcciones:\n"
                "• Orillas hacia abajo: 3 cm.\n"
                "• Orillas hacia arriba (los 'techitos'): juntas miden 3 cm.\n"
                "• Orillas a la izquierda: 3 cm, y a la derecha: 3 cm.\n\n"
                "Perímetro total = 3 + 3 + 3 + 3 = 12 cm."
            ),
            "idea_clave": "En figuras escalonadas, las orillas de arriba suman lo mismo que la base, y las de los lados lo mismo que la altura.",
        },
        "reto": {
            "id": "D07-R",
            "nivel": "Reto",
            "area": "Aritmética",
            "titulo": "La bolsa de 30 galletas",
            "fuente": "Eliminatorio Estatal OMM 2015 · Problema #7",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Tres hermanas compraron una bolsa de 30 galletas. "
                "Fernanda pagó $8, Juana pagó $5 y María José pagó $2.\n\n"
                "Si reparten las galletas en proporción a lo que pagó cada una, "
                "¿cuántas galletas le tocan a Fernanda?"
            ),
            "pista_papas": "Primero sumen cuánto costó toda la bolsa, y calculen cuántas galletas vale cada peso.",
            "respuesta": "16 galletas",
            "solucion": (
                "1) Entre las tres pagaron $8 + $5 + $2 = $15 por 30 galletas.\n"
                "2) Eso significa que cada peso compra 30 ÷ 15 = 2 galletas.\n"
                "3) Como Fernanda puso $8, le tocan 8 × 2 = 16 galletas."
            ),
            "idea_clave": "Encontrar el valor de 'una unidad' (cuántas galletas por 1 peso) hace cualquier reparto proporcional muy fácil.",
        },
    },

    # ===================== SEMANA 2: TRUCOS DE CONTEO, SIMETRÍA Y LÓGICA =====================
    {
        "dia": 8,
        "semana": 2,
        "tema_semana": "Patrones y miradas nuevas",
        "facil": {
            "id": "D08-F",
            "nivel": "Calentamiento",
            "area": "Números",
            "titulo": "Años con suma 9",
            "fuente": "Canguro Matemático 2016 · Nivel Escolar #6",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "La suma de los dígitos del año 2016 es 9 (porque 2 + 0 + 1 + 6 = 9).\n\n"
                "¿Cuál fue el siguiente año después de 2016 cuya suma de dígitos volvió a ser 9?"
            ),
            "pista_papas": "Para que sea el más cercano después de 2016, intenta dejar fijos el 2 y el 0 del principio.",
            "respuesta": "2025",
            "solucion": (
                "Queremos el menor año mayor que 2016 cuyos dígitos sumen 9.\n\n"
                "Si dejamos '20__' al inicio, los últimos dos dígitos deben sumar 9 − 2 = 7.\n"
                "Después del 16, el siguiente par que suma 7 es 25 (2 + 5 = 7).\n\n"
                "El año es 2025."
            ),
            "idea_clave": "Para encontrar el siguiente número más cercano, modifica lo menos posible las cifras de la izquierda.",
        },
        "reto": {
            "id": "D08-R",
            "nivel": "Reto",
            "area": "Combinatoria",
            "titulo": "Pagando $15 con monedas",
            "fuente": "Eliminatorio Estatal OMM 2016 · Problema #4",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Pablo debe pagarle $15 a Mario y tiene suficientes monedas de $1, $2 y $5.\n\n"
                "¿De cuántas maneras distintas puede juntar exactamente $15?"
            ),
            "pista_papas": "Sugiérele hacer una lista ordenada según cuántas monedas de $5 use (3, 2, 1 o 0).",
            "respuesta": "18 maneras",
            "solucion": (
                "Ordenamos por la cantidad de monedas de $5 (lo que falte tras elegir las de $2 se completa con monedas de $1):\n"
                "• 3 de $5 (falta $0): 0 de $2 → 1 manera.\n"
                "• 2 de $5 (falta $5): 0, 1 o 2 de $2 → 3 maneras.\n"
                "• 1 de $5 (falta $10): de 0 a 5 de $2 → 6 maneras.\n"
                "• 0 de $5 (falta $15): de 0 a 7 de $2 → 8 maneras.\n\n"
                "Total: 1 + 3 + 6 + 8 = 18 maneras."
            ),
            "idea_clave": "En conteo, ordenar por casos (empezando por la moneda más grande) evita olvidar o repetir combinaciones.",
        },
    },
    {
        "dia": 9,
        "semana": 2,
        "tema_semana": "Patrones y miradas nuevas",
        "facil": {
            "id": "D09-F",
            "nivel": "Calentamiento",
            "area": "Álgebra",
            "titulo": "Las balanzas de Rita y Dita",
            "fuente": "Canguro Matemático 2015 · Nivel Benjamín #4",
            "requiere_figura": True,
            "figura_problema": "d09_facil_prob.png",
            "figura_solucion": "d09_facil_sol.png",
            "enunciado": (
                "En la primera balanza, Rita y Dita juntas pesan 8 kg.\n"
                "En la segunda, Rita con una pesa de 2 kg equilibran a Dita.\n\n"
                "¿Cuánto pesa Dita?"
            ),
            "pista_papas": "Pregúntale: ¿qué pasa si en la primera balanza cambias a Dita por 'Rita + 2 kg'?",
            "respuesta": "5 kg",
            "solucion": (
                "1) La segunda balanza dice que Dita pesa 2 kg más que Rita.\n"
                "2) Si en la primera balanza quitamos esos 2 kg de ventaja, quedan 6 kg "
                "repartidos por igual entre las dos → Rita pesa 3 kg.\n"
                "3) Entonces Dita pesa 3 + 2 = 5 kg.\n"
                "Comprobación: 3 + 5 = 8 kg y 3 + 2 = 5 kg."
            ),
            "idea_clave": "Cuando conoces la suma y la diferencia de dos cantidades, resta la diferencia y divide entre 2.",
        },
        "reto": {
            "id": "D09-R",
            "nivel": "Reto",
            "area": "Geometría",
            "titulo": "Zigzag de siete triángulos",
            "fuente": "Canguro Matemático 2017 · Nivel Benjamín #8",
            "requiere_figura": True,
            "figura_problema": "d09_reto_prob.png",
            "figura_solucion": "d09_reto_sol.png",
            "enunciado": (
                "La línea punteada y el camino en zigzag forman 7 triángulos equiláteros "
                "(cada uno con sus 3 lados iguales).\n\n"
                "Si la línea punteada mide 20 cm, ¿cuánto mide el camino en zigzag?"
            ),
            "pista_papas": "No importa el tamaño de cada triángulo: compara en UN solo triángulo el camino por arriba vs. su base punteada.",
            "respuesta": "40 cm",
            "solucion": (
                "En cualquier triángulo equilátero, sus 3 lados miden lo mismo.\n\n"
                "Por eso, en cada uno de los 7 triángulos, los 2 lados del zigzag miden "
                "exactamente el doble que su pedazo en la línea punteada.\n\n"
                "Al juntar los 7 triángulos, el zigzag completo mide el doble de la línea punteada: "
                "2 × 20 = 40 cm."
            ),
            "idea_clave": "Si la misma proporción (el doble) se cumple en cada pieza, también se cumple en el total.",
        },
    },
    {
        "dia": 10,
        "semana": 2,
        "tema_semana": "Patrones y miradas nuevas",
        "facil": {
            "id": "D10-F",
            "nivel": "Calentamiento",
            "area": "Combinatoria",
            "titulo": "Ronda de niñas",
            "fuente": "Canguro Matemático 2017 · Nivel Escolar #12",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Un grupo de niñas está sentado formando un círculo.\n\n"
                "Gaby es la cuarta a la izquierda de Vero y la séptima a la derecha de Vero. "
                "¿Cuántas niñas hay en el grupo?"
            ),
            "pista_papas": "Anímalo a dibujar un círculo con Vero arriba y contar pasitos a izquierda y derecha hasta llegar a Gaby.",
            "respuesta": "11 niñas",
            "solucion": (
                "• Si Gaby es la 4ª a la izquierda de Vero, hay 3 niñas entre ellas por ese lado.\n"
                "• Si Gaby es la 7ª a la derecha de Vero, hay 6 niñas entre ellas por el otro lado.\n\n"
                "Sumamos a todas: 3 + 6 + Vero + Gaby = 11 niñas."
            ),
            "idea_clave": "Al contar posiciones, cuida no contar dos veces a los extremos (ni olvidarlos).",
        },
        "reto": {
            "id": "D10-R",
            "nivel": "Reto",
            "area": "Números",
            "titulo": "El rectángulo de 40 cuadritos",
            "fuente": "Canguro Matemático 2018 · Nivel Benjamín #6",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Un rectángulo está dividido en 40 cuadritos iguales. "
                "Sunya eligió una columna y la coloreó completa.\n\n"
                "Quedó un número PAR de columnas sin colorear (y al menos una). "
                "¿Cuántos cuadritos quedaron sin colorear?"
            ),
            "pista_papas": "Pregúntale: si quitaste 1 columna y quedó un número par, el total de columnas ¿era par o impar? ¿Qué números impares dividen exactamente al 40?",
            "respuesta": "32 cuadritos",
            "solucion": (
                "1) 1 columna coloreada + un número par sin colorear = total IMPAR de columnas (mayor que 1).\n"
                "2) Las formas de armar 40 cuadritos son 1×40, 2×20, 4×10 y 5×8.\n"
                "3) El único número impar mayor que 1 ahí es 5 → hay 5 columnas de 8 cuadritos cada una.\n"
                "4) Quedaron 4 columnas sin colorear: 4 × 8 = 32 cuadritos."
            ),
            "idea_clave": "Las pistas de 'par o impar' combinadas con divisores eliminan casi todas las opciones de golpe.",
        },
    },
    {
        "dia": 11,
        "semana": 2,
        "tema_semana": "Patrones y miradas nuevas",
        "facil": {
            "id": "D11-F",
            "nivel": "Calentamiento",
            "area": "Aritmética",
            "titulo": "Cuadritos de tres colores",
            "fuente": "Canguro Matemático 2017 · Nivel Benjamín #9",
            "requiere_figura": True,
            "figura_problema": "d11_facil_prob.png",
            "figura_solucion": "d11_facil_sol.png",
            "enunciado": (
                "Martín quiere colorear los cuadritos de este rectángulo de 3 × 6:\n"
                "• Una tercera parte azules\n"
                "• La mitad amarillos\n"
                "• El resto rojos\n\n"
                "¿Cuántos cuadritos deben ser rojos?"
            ),
            "pista_papas": "Primero cuenten cuántos cuadritos hay en total, y luego calculen cuántos son 'la mitad' y 'la tercera parte'.",
            "respuesta": "3 cuadritos",
            "solucion": (
                "1) El rectángulo tiene 3 × 6 = 18 cuadritos en total.\n"
                "2) Azules (la tercera parte): 18 ÷ 3 = 6 cuadritos.\n"
                "3) Amarillos (la mitad): 18 ÷ 2 = 9 cuadritos.\n"
                "4) Rojos (el resto): 18 − 6 − 9 = 3 cuadritos."
            ),
            "idea_clave": "Cuando las fracciones se refieren al mismo total, tradúcelas primero a cantidades enteras.",
        },
        "reto": {
            "id": "D11-R",
            "nivel": "Reto",
            "area": "Álgebra",
            "titulo": "Tres lados de un rectángulo",
            "fuente": "Eliminatorio Estatal OMM 2015 · Problema #19",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Monserrat sumó las longitudes de tres lados de un rectángulo y obtuvo 44 cm.\n\n"
                "Isabela sumó tres lados del mismo rectángulo y obtuvo 40 cm. "
                "¿Cuál es el perímetro del rectángulo?"
            ),
            "pista_papas": "No busquen cuánto mide cada lado todavía: ¿qué pasa si SUMAN los 44 cm de Monserrat con los 40 cm de Isabela?",
            "respuesta": "56 cm",
            "solucion": (
                "• Monserrat sumó 2 lados largos + 1 corto = 44 cm.\n"
                "• Isabela sumó 1 lado largo + 2 cortos = 40 cm.\n\n"
                "Si juntamos ambas sumas: 3 largos + 3 cortos = 84 cm.\n"
                "Dividiendo entre 3: 1 largo + 1 corto = 28 cm.\n"
                "El perímetro (2 largos + 2 cortos) es 2 × 28 = 56 cm."
            ),
            "idea_clave": "Sumar dos pistas simétricas suele dar directamente lo que buscas sin despejar incógnitas.",
        },
    },
    {
        "dia": 12,
        "semana": 2,
        "tema_semana": "Patrones y miradas nuevas",
        "facil": {
            "id": "D12-F",
            "nivel": "Calentamiento",
            "area": "Geometría",
            "titulo": "El cubo desdoblado de Hansel",
            "fuente": "Canguro Matemático 2015 · Nivel Benjamín #12",
            "requiere_figura": True,
            "figura_problema": "d12_facil_prob.png",
            "figura_solucion": "d12_facil_sol.png",
            "enunciado": (
                "En la figura se muestra un cubo de cartón desdoblado.\n\n"
                "Al armarlo, Hansel sumó los números de cada pareja de caras opuestas. "
                "¿Qué tres sumas obtuvo?"
            ),
            "pista_papas": "Imagina que el cuadrito 2 se queda pegado a la mesa y doblas los demás hacia arriba; si cuesta verlo, ¡recorten el molde en un papelito!",
            "respuesta": "4, 6 y 11",
            "solucion": (
                "Si dejamos la cara 2 como base:\n"
                "• Las caras 1 y 3 se levantan frente a frente → 1 + 3 = 4.\n"
                "• La cara 4 queda como tapa, opuesta al 2 → 2 + 4 = 6.\n"
                "• Las caras 5 y 6 cierran el frente y atrás → 5 + 6 = 11.\n\n"
                "Las tres sumas son 4, 6 y 11."
            ),
            "idea_clave": "En un molde de cubo, dos caras en fila separadas por un solo cuadro siempre quedan opuestas.",
        },
        "reto": {
            "id": "D12-R",
            "nivel": "Reto",
            "area": "Aritmética",
            "titulo": "El libro de 239 páginas",
            "fuente": "Eliminatorio Estatal OMM 2015 · Problema #5",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Sofía tiene un libro de 239 páginas. Lee 3 páginas cada día entre semana "
                "(lunes a viernes) y 5 páginas cada sábado y domingo.\n\n"
                "Si empieza un domingo, ¿qué día de la semana terminará el libro?"
            ),
            "pista_papas": "Pregúntale cuántas páginas avanza Sofía en UNA semana completa, y cuántas semanas completas caben antes de llegar a 239.",
            "respuesta": "Miércoles",
            "solucion": (
                "1) En cada semana completa lee: (5 × 3) + (2 × 5) = 15 + 10 = 25 páginas.\n"
                "2) En 9 semanas completas (de domingo a sábado) lee 9 × 25 = 225 páginas. "
                "Termina la semana 9 un sábado.\n"
                "3) Le faltan 239 − 225 = 14 páginas:\n"
                "Domingo (−5 → quedan 9), lunes (−3 → 6), martes (−3 → 3), miércoles (−3 → 0).\n\n"
                "Termina el miércoles."
            ),
            "idea_clave": "En procesos que se repiten por ciclos (semanas), avanza en bloques grandes y cuenta a mano solo el final.",
        },
    },
    {
        "dia": 13,
        "semana": 2,
        "tema_semana": "Patrones y miradas nuevas",
        "facil": {
            "id": "D13-F",
            "nivel": "Calentamiento",
            "area": "Números",
            "titulo": "Seis equipos iguales",
            "fuente": "Canguro Matemático 2017 · Nivel Benjamín #3",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "A una competencia se inscribieron primero 13 niños y luego 19 más.\n\n"
                "Se deben formar 6 equipos con la misma cantidad de niños. "
                "¿Al menos cuántos niños más deben inscribirse?"
            ),
            "pista_papas": "Sumen primero los inscritos y busquen en la tabla del 6 el primer número mayor o igual.",
            "respuesta": "4 niños",
            "solucion": (
                "1) En total hay 13 + 19 = 32 niños inscritos.\n"
                "2) Para formar 6 equipos iguales necesitamos un múltiplo de 6: "
                "6×5 = 30 (no alcanza), 6×6 = 36 (sí alcanza).\n"
                "3) Faltan 36 − 32 = 4 niños."
            ),
            "idea_clave": "Cuando repartes en grupos exactos, busca el siguiente múltiplo del número de grupos.",
        },
        "reto": {
            "id": "D13-R",
            "nivel": "Reto",
            "area": "Combinatoria",
            "titulo": "¿Quiénes estudiaron?",
            "fuente": "Eliminatorio Estatal OMM 2015 · Problema #10",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Max preguntó a 5 amigos cuántos estudiaron. Respondieron: Octavio '0', "
                "Gabriela '1', Sunya '2', Marco '3' y Claudia '4'.\n\n"
                "Los que estudiaron dicen la verdad y los que no, mienten. ¿Cuántos estudiaron?"
            ),
            "pista_papas": "Fíjense que todos dicen cantidades distintas: ¿pueden DOS amigos estar diciendo la verdad al mismo tiempo?",
            "respuesta": "1 amigo (Gabriela)",
            "solucion": (
                "Como todos dicen un número distinto, a lo más UNO puede decir la verdad; "
                "eso quiere decir que estudiaron 0 o 1.\n\n"
                "• Si estudiaron 0, Octavio ('0') diría la verdad, ¡pero entonces sí habría estudiado! (Contradicción).\n"
                "• Si estudió 1, solo Gabriela ('1') dice la verdad y los otros 4 mienten. ¡Todo cuadra!"
            ),
            "idea_clave": "Cuando varias afirmaciones se contradicen entre sí, a lo más una puede ser verdadera.",
        },
    },
    {
        "dia": 14,
        "semana": 2,
        "tema_semana": "Patrones y miradas nuevas",
        "facil": {
            "id": "D14-F",
            "nivel": "Calentamiento",
            "area": "Álgebra",
            "titulo": "Mancha de tinta en la tabla",
            "fuente": "Canguro Matemático 2017 · Nivel Benjamín #1",
            "requiere_figura": True,
            "figura_problema": "d14_facil_prob.png",
            "figura_solucion": "d14_facil_sol.png",
            "enunciado": (
                "A esta tabla de sumas se le cayó tinta encima.\n\n"
                "Cada casilla interior es la suma del número de su fila y el de su columna. "
                "¿Qué número va en lugar de la estrella?"
            ),
            "pista_papas": "Usa el 10 que está visible en la esquina inferior derecha para descubrir qué número quedó tapado a la izquierda.",
            "respuesta": "15",
            "solucion": (
                "1) En la última columna, la suma de la fila de abajo con 2 da 10 → "
                "el número escondido en esa fila es 10 − 2 = 8.\n"
                "2) La estrella está en la fila del 8 y la columna del 7.\n"
                "3) Por tanto, la estrella vale 8 + 7 = 15."
            ),
            "idea_clave": "En tablas incompletas, usa cualquier casilla visible para reconstruir los encabezados ocultos.",
        },
        "reto": {
            "id": "D14-R",
            "nivel": "Reto",
            "area": "Números",
            "titulo": "Pares que no son múltiplos de 3",
            "fuente": "Eliminatorio Estatal OMM 2016 · Problema #3",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Entre el 1 y el 750 (incluyendo ambos), ¿cuántos números son múltiplos de 2 "
                "pero NO son múltiplos de 3?"
            ),
            "pista_papas": "Pregúntale primero cuántos pares hay hasta el 750, y luego qué tipo de números son múltiplos de 2 Y de 3 al mismo tiempo.",
            "respuesta": "250 números",
            "solucion": (
                "1) Múltiplos de 2 (pares) del 1 al 750: 750 ÷ 2 = 375.\n"
                "2) Los que además son múltiplos de 3 son los múltiplos de 6: 750 ÷ 6 = 125.\n"
                "3) Quitamos esos 125 para quedarnos solo con los que NO son múltiplos de 3:\n"
                "375 − 125 = 250."
            ),
            "idea_clave": "Para contar lo que cumple A pero NO B, cuenta todos los de A y resta los que cumplen ambos.",
        },
    },

    # ===================== SEMANA 3: MIRAR DESDE OTRO ÁNGULO =====================
    {
        "dia": 15,
        "semana": 3,
        "tema_semana": "Mirar desde otro ángulo",
        "facil": {
            "id": "D15-F",
            "nivel": "Calentamiento",
            "area": "Combinatoria",
            "titulo": "Turnos en la escuela",
            "fuente": "Canguro Matemático 2016 · Nivel Escolar #10",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "María, Cristina y Natalia trabajan en una escuela. De lunes a viernes (5 días), "
                "cada día van exactamente dos de ellas.\n\n"
                "Si María trabaja 3 días y Cristina trabaja 4, ¿cuántos días trabaja Natalia?"
            ),
            "pista_papas": "En vez de armar el horario día por día, cuenten cuántos 'turnos' en total se cubren en los 5 días.",
            "respuesta": "3 días",
            "solucion": (
                "1) Son 5 días y cada día van 2 personas → en total hay 5 × 2 = 10 turnos en la semana.\n"
                "2) Entre María y Cristina cubren 3 + 4 = 7 turnos.\n"
                "3) Los turnos restantes son de Natalia: 10 − 7 = 3 días."
            ),
            "idea_clave": "Contar el total de dos formas (por días y por personas) ahorra armar el calendario completo.",
        },
        "reto": {
            "id": "D15-R",
            "nivel": "Reto",
            "area": "Geometría",
            "titulo": "Dos círculos en un rectángulo",
            "fuente": "Canguro Matemático 2018 · Nivel Benjamín #11",
            "requiere_figura": True,
            "figura_problema": "d15_reto_prob.png",
            "figura_solucion": "d15_reto_sol.png",
            "enunciado": (
                "Un rectángulo de 7 × 11 contiene dos círculos iguales.\n\n"
                "Cada círculo toca tres lados del rectángulo. "
                "¿Cuál es la distancia entre los centros de los círculos?"
            ),
            "pista_papas": "Si cada círculo toca arriba y abajo (altura 7), ¿cuánto mide su radio? ¿Y qué tan lejos está cada centro de su pared lateral?",
            "respuesta": "4",
            "solucion": (
                "1) Como cada círculo toca el lado de arriba y el de abajo, su diámetro es 7, "
                "así que su radio mide 3.5.\n"
                "2) El centro izquierdo está a 3.5 de la pared izquierda, y el derecho a 3.5 de la pared derecha.\n"
                "3) La distancia entre los centros es 11 − 3.5 − 3.5 = 4."
            ),
            "idea_clave": "En problemas con círculos que tocan paredes, marca siempre el radio desde el centro hasta cada punto de contacto.",
        },
    },
    {
        "dia": 16,
        "semana": 3,
        "tema_semana": "Mirar desde otro ángulo",
        "facil": {
            "id": "D16-F",
            "nivel": "Calentamiento",
            "area": "Aritmética",
            "titulo": "Los gatos de la abuela",
            "fuente": "Canguro Matemático 2016 · Nivel Benjamín #9",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "La abuela compró suficiente comida para alimentar a sus 4 gatos durante 12 días.\n\n"
                "De regreso a casa recogió otros 2 gatos. ¿Para cuántos días le alcanzará la comida?"
            ),
            "pista_papas": "Calcula cuántas 'porciones de 1 gato por 1 día' hay en toda la bolsa.",
            "respuesta": "8 días",
            "solucion": (
                "1) Comida para 4 gatos durante 12 días = 4 × 12 = 48 porciones diarias.\n"
                "2) Ahora tiene 4 + 2 = 6 gatos.\n"
                "3) Las 48 porciones alcanzan para 48 ÷ 6 = 8 días."
            ),
            "idea_clave": "Al compartir una reserva fija entre más integrantes, calcula primero el total de porciones.",
        },
        "reto": {
            "id": "D16-R",
            "nivel": "Reto",
            "area": "Álgebra",
            "titulo": "Clases de piano",
            "fuente": "Eliminatorio Estatal OMM 2014 · Problema #11",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Diego tiene clases de piano todos los lunes y jueves. "
                "Ana tiene clases un lunes sí y un lunes no. Empezaron el mismo lunes.\n\n"
                "Si Diego ha ido a 15 clases más que Ana, ¿hace cuántas semanas empezaron?"
            ),
            "pista_papas": "Agrupen el tiempo de 2 en 2 semanas: en cada bloque de 2 semanas, ¿cuántas clases toma Diego y cuántas toma Ana?",
            "respuesta": "10 semanas",
            "solucion": (
                "1) Cada 2 semanas completas:\n"
                "   • Diego va a 4 clases (2 lunes y 2 jueves).\n"
                "   • Ana va a 1 clase (solo el primer lunes).\n"
                "2) Así, Diego le saca 4 − 1 = 3 clases de ventaja cada 2 semanas.\n"
                "3) Para juntar 15 clases de ventaja necesita 15 ÷ 3 = 5 bloques de 2 semanas = 10 semanas."
            ),
            "idea_clave": "Cuando dos rutinas tienen distintos ritmos, agrúpalas en un ciclo común (aquí, cada 2 semanas).",
        },
    },
    {
        "dia": 17,
        "semana": 3,
        "tema_semana": "Mirar desde otro ángulo",
        "facil": {
            "id": "D17-F",
            "nivel": "Calentamiento",
            "area": "Geometría",
            "titulo": "Cuadrado dentro de cuadrado",
            "fuente": "Canguro Matemático 2016 · Nivel Benjamín #3",
            "requiere_figura": True,
            "figura_problema": "d17_facil_prob.png",
            "figura_solucion": "d17_facil_sol.png",
            "enunciado": (
                "Lorena dibujó un cuadrado de lado 10 cm y unió los puntos medios "
                "de sus lados para formar un cuadrado más pequeño.\n\n"
                "¿Cuál es el área del cuadrado pequeño?"
            ),
            "pista_papas": "Dibuja una cruz por la mitad del cuadrado grande (horizontal y vertical): ¡mira los triángulos que se forman!",
            "respuesta": "50 cm²",
            "solucion": (
                "1) El cuadrado grande tiene área 10 × 10 = 100 cm².\n"
                "2) Si trazamos una cruz por los puntos medios, el cuadrado grande queda "
                "dividido en 8 triángulos iguales.\n"
                "3) El cuadrado sombreado usa exactamente 4 de esos 8 triángulos (la mitad): 50 cm²."
            ),
            "idea_clave": "Dividir una figura en piezas iguales revela áreas sin necesidad de usar fórmulas complicadas.",
        },
        "reto": {
            "id": "D17-R",
            "nivel": "Reto",
            "area": "Números",
            "titulo": "Ocho equipos parejos",
            "fuente": "Canguro Matemático 2018 · Nivel Benjamín #8",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Se inscribieron 19 hombres y 11 mujeres. Deben formarse 8 equipos iguales "
                "y cada equipo debe tener tantos hombres como mujeres.\n\n"
                "¿Cuántas personas deben inscribirse como mínimo para lograrlo?"
            ),
            "pista_papas": "Si cada uno de los 8 equipos tiene el mismo número de hombres, el total de hombres debe ser múltiplo de 8. ¿Cuál es el primero mayor a 19?",
            "respuesta": "18 personas",
            "solucion": (
                "1) Como hay 8 equipos iguales, el total de hombres debe ser múltiplo de 8.\n"
                "2) Ya hay 19 hombres; el siguiente múltiplo de 8 es 24 (3 hombres por equipo).\n"
                "3) Como cada equipo tiene igual cantidad de mujeres, también necesitamos 24 mujeres.\n"
                "4) Faltan (24 − 19) = 5 hombres y (24 − 11) = 13 mujeres → 5 + 13 = 18 personas."
            ),
            "idea_clave": "Separar las condiciones por grupo (primero los hombres, luego las mujeres) despeja el mínimo de inmediato.",
        },
    },
    {
        "dia": 18,
        "semana": 3,
        "tema_semana": "Mirar desde otro ángulo",
        "facil": {
            "id": "D18-F",
            "nivel": "Calentamiento",
            "area": "Números",
            "titulo": "El número que sobra",
            "fuente": "Canguro Matemático 2017 · Nivel Benjamín #7",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Se eligen cuatro de los números 1, 3, 4, 5 y 7 para escribirlos en los espacios "
                "y que la igualdad sea correcta:\n\n"
                "□ + □ = □ + □\n\n"
                "¿Cuál de los cinco números NO se usa?"
            ),
            "pista_papas": "Además de probar parejas, observa cuáles números son impares y cuál es el único par.",
            "respuesta": "El 4",
            "solucion": (
                "Con 1, 3, 5 y 7 logramos: 1 + 7 = 8 y 3 + 5 = 8, así que sobra el 4.\n\n"
                "¿Por qué es el único posible? Si usaras el 4 (par), tendría que sumarse con "
                "un impar (resultado impar), pero los otros dos números serían impares y su suma es par. ¡Imposible!"
            ),
            "idea_clave": "Fijarse en pares e impares suele mostrar al instante qué casos son imposibles.",
        },
        "reto": {
            "id": "D18-R",
            "nivel": "Reto",
            "area": "Aritmética",
            "titulo": "La bolsa de dulces",
            "fuente": "Eliminatorio Estatal OMM 2014 · Problema #4",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Cuatro hermanos se repartieron una bolsa de dulces.\n\n"
                "Los tres mayores se quedaron cada uno con 2/3 de lo que les habría tocado "
                "en un reparto en partes iguales. ¿Qué porcentaje le quedó al menor?"
            ),
            "pista_papas": "Pueden imaginar que la bolsa trae 12 dulces (o 100 dulces): ¡con un número cómodo las fracciones salen sin dolor!",
            "respuesta": "50%",
            "solucion": (
                "Imaginemos que la bolsa tiene 12 dulces.\n"
                "• En reparto parejo, a cada uno le tocarían 12 ÷ 4 = 3 dulces.\n"
                "• Cada hermano mayor tomó 2/3 de 3 = 2 dulces.\n"
                "• Entre los tres mayores tomaron 3 × 2 = 6 dulces.\n"
                "• Al hermano menor le quedaron 12 − 6 = 6 dulces, o sea, la mitad: 50%."
            ),
            "idea_clave": "Cuando un problema pregunta porcentajes sin dar la cantidad total, ¡inventa un total cómodo (como 12 o 100)!",
        },
    },
    {
        "dia": 19,
        "semana": 3,
        "tema_semana": "Mirar desde otro ángulo",
        "facil": {
            "id": "D19-F",
            "nivel": "Calentamiento",
            "area": "Álgebra",
            "titulo": "Las tiras de madera de Azucena",
            "fuente": "Canguro Matemático 2015 · Nivel Benjamín #5",
            "requiere_figura": True,
            "figura_problema": "d19_facil_prob.png",
            "figura_solucion": "d19_facil_sol.png",
            "enunciado": (
                "Azucena tiene 4 tiras de madera iguales. Pega dos con un traslape de 10 cm "
                "y obtiene una tira de 50 cm.\n\n"
                "Con las otras dos quiere formar una tira de 56 cm. ¿Cuánto debe medir el traslape?"
            ),
            "pista_papas": "Si las separa (quita el traslape de 10 cm), ¿cuánto miden las dos tiras puestas punta con punta?",
            "respuesta": "4 cm",
            "solucion": (
                "1) Al traslapar 10 cm se 'pierden' 10 cm de largo, así que sin traslape "
                "las dos tiras juntas miden 50 + 10 = 60 cm (cada una mide 30 cm).\n"
                "2) Para que ahora midan 56 cm en total, debemos traslapar:\n"
                "60 − 56 = 4 cm."
            ),
            "idea_clave": "Cada centímetro que se encima acorta la longitud total exactamente en ese mismo centímetro.",
        },
        "reto": {
            "id": "D19-R",
            "nivel": "Reto",
            "area": "Combinatoria",
            "titulo": "Dispensadores mal etiquetados",
            "fuente": "Eliminatorio Estatal OMM 2015 · Problema #30",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Hay 3 dispensadores de dulces: uno de cereza, uno de limón y uno surtido. "
                "TODAS las etiquetas quedaron equivocadas.\n\n"
                "¿Cuál es la menor cantidad de dulces que debes sacar para saber qué contiene cada uno?"
            ),
            "pista_papas": "Pregúntale: ¿de cuál dispensador conviene sacar el primer dulce para aprender MÁS información? (Pista: el que dice 'Surtido' NO es surtido).",
            "respuesta": "1 dulce",
            "solucion": (
                "¡Basta sacar 1 solo dulce del dispensador que dice 'Surtido'!\n\n"
                "Como su etiqueta está mal, ese dispensador NO puede ser surtido: es de un solo sabor. "
                "Por ejemplo, si sale limón → ese es el de Limón.\n\n"
                "Entonces el que dice 'Cereza' no puede ser cereza ni limón → es el Surtido. "
                "Y el que dice 'Limón' tiene que ser el de Cereza."
            ),
            "idea_clave": "Empieza siempre por la pista más restrictiva: saber qué NO es el 'Surtido' resuelve los tres.",
        },
    },
    {
        "dia": 20,
        "semana": 3,
        "tema_semana": "Mirar desde otro ángulo",
        "facil": {
            "id": "D20-F",
            "nivel": "Calentamiento",
            "area": "Aritmética",
            "titulo": "La cubeta de Cecilia",
            "fuente": "Eliminatorio Estatal OMM 2014 · Problema #1",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Una cubeta tiene agua hasta la mitad de su capacidad.\n\n"
                "Cuando Cecilia agrega 2 litros, el agua sube hasta tres cuartos de la cubeta. "
                "¿Cuál es la capacidad total de la cubeta?"
            ),
            "pista_papas": "Dibuja una cubeta partida en 4 franjas iguales: pinta 2 franjas (la mitad) y mira cuántas franjas subió al llegar a 3/4.",
            "respuesta": "8 litros",
            "solucion": (
                "1) La mitad equivale a 2/4 de la cubeta.\n"
                "2) Al pasar de 2/4 a 3/4, subió exactamente 1/4 de la cubeta.\n"
                "3) Como 1/4 son 2 litros, la cubeta completa (4 cuartos) guarda 4 × 2 = 8 litros."
            ),
            "idea_clave": "Escribir las fracciones con el mismo denominador (1/2 = 2/4) hace la resta instantánea.",
        },
        "reto": {
            "id": "D20-R",
            "nivel": "Reto",
            "area": "Geometría",
            "titulo": "La figura de 8 semicírculos",
            "fuente": "Canguro Matemático 2018 · Nivel Escolar #12",
            "requiere_figura": True,
            "figura_problema": "d20_reto_prob.png",
            "figura_solucion": "d20_reto_sol.png",
            "enunciado": (
                "El contorno de esta figura está formado por 8 semicírculos iguales de radio 1 cm, "
                "apoyados en los lados de un cuadrado (vértices marcados con puntos).\n\n"
                "¿Cuánto mide el área sombreada?"
            ),
            "pista_papas": "Dile que imagine recortar con tijeras los 4 'chipotes' que sobresalen: ¿dónde encajan exactito?",
            "respuesta": "16 cm²",
            "solucion": (
                "¡No hace falta usar π!\n\n"
                "1) Cada lado del cuadrado contiene 2 semicírculos de diámetro 2 cm → el cuadrado mide 4 cm por lado.\n"
                "2) Los 4 semicírculos que salen del cuadrado encajan exactito en los 4 huecos que entran.\n"
                "3) Al moverlos, formamos un cuadrado limpio de 4 × 4 = 16 cm²."
            ),
            "idea_clave": "Antes de calcular curvas con π, revisa si puedes recortar y reacomodar piezas en una figura sencilla.",
        },
    },
    {
        "dia": 21,
        "semana": 3,
        "tema_semana": "Mirar desde otro ángulo",
        "facil": {
            "id": "D21-F",
            "nivel": "Calentamiento",
            "area": "Combinatoria",
            "titulo": "Cortes en el hilo",
            "fuente": "Canguro Matemático 2017 · Nivel Benjamín #5",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Javier marcó un hilo para cortarlo en 9 pedazos iguales, y Lupita marcó el mismo "
                "hilo para cortarlo en 8 pedazos iguales.\n\n"
                "Si se corta el hilo en TODAS las marcas de ambos, ¿cuántos pedazos se obtienen?"
            ),
            "pista_papas": "Dos preguntas clave: 1) ¿Cuántos cortes necesitas para sacar 9 pedazos? 2) ¿Alguna marca de Javier cae justo encima de una de Lupita?",
            "respuesta": "16 pedazos",
            "solucion": (
                "1) Para sacar 9 pedazos se hacen 8 marcas (en 1/9, 2/9, ..., 8/9).\n"
                "2) Para sacar 8 pedazos se hacen 7 marcas (en 1/8, 2/8, ..., 7/8).\n"
                "3) Como 8 y 9 no comparten divisores mayores que 1, ninguna marca coincide.\n"
                "4) En total se hacen 8 + 7 = 15 cortes, que producen 15 + 1 = 16 pedazos."
            ),
            "idea_clave": "Cada corte nuevo divide un pedazo en dos, así que el total de pedazos siempre es (cortes + 1).",
        },
        "reto": {
            "id": "D21-R",
            "nivel": "Reto",
            "area": "Álgebra",
            "titulo": "Mesas y sillas del restaurante",
            "fuente": "Canguro Matemático 2016 · Nivel Benjamín #11",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Luis recibió mesas y sillas para su restaurante. Si pone 4 sillas en cada mesa, "
                "le faltan 6 sillas.\n\n"
                "Si junta las mesas en parejas con 6 sillas por pareja (3 por mesa), "
                "le sobran 4 sillas. ¿Cuántas mesas tiene?"
            ),
            "pista_papas": "Compara los dos acomodos: pasar de 3 sillas por mesa a 4 sillas por mesa pide 1 silla extra por mesa. ¿Cuántas sillas de diferencia hay entre 'sobran 4' y 'faltan 6'?",
            "respuesta": "10 mesas",
            "solucion": (
                "• Acomodo 1: 3 sillas por mesa → sobran 4 sillas.\n"
                "• Acomodo 2: 4 sillas por mesa → faltan 6 sillas.\n\n"
                "Para subir de 3 a 4 sillas en cada mesa necesitamos usar las 4 que sobraban "
                "y todavía pedir 6 más: ¡10 sillas en total!\n"
                "Como es 1 silla extra por mesa, hay 10 mesas (y 34 sillas)."
            ),
            "idea_clave": "Comparar lo que sobra y lo que falta al cambiar el reparto en 1 por unidad da directo el número de grupos.",
        },
    },

    # ===================== SEMANA 4: DESAFÍOS EXPLORADOR OMM =====================
    {
        "dia": 22,
        "semana": 4,
        "tema_semana": "Desafíos Explorador OMM",
        "facil": {
            "id": "D22-F",
            "nivel": "Calentamiento",
            "area": "Geometría",
            "titulo": "Dos rectángulos encajados",
            "fuente": "Canguro Matemático 2017 · Nivel Escolar #10",
            "requiere_figura": True,
            "figura_problema": "d22_facil_prob.png",
            "figura_solucion": "d22_facil_sol.png",
            "enunciado": (
                "El diagrama muestra dos rectángulos cuyos lados son paralelos, "
                "separados por las distancias indicadas.\n\n"
                "¿Cuál es la diferencia entre los perímetros de los dos rectángulos?"
            ),
            "pista_papas": "Aunque no conozcan el tamaño del rectángulo chico, pregúntale: ¿cuántos metros MÁS ancha es la base grande y cuánto MÁS alta es la altura grande?",
            "respuesta": "24 m",
            "solucion": (
                "No necesitamos las medidas del rectángulo interior:\n"
                "• La base grande es 3 + 4 = 7 m más larga (eso suma 7 m arriba y 7 m abajo).\n"
                "• La altura grande es 2 + 3 = 5 m más alta (eso suma 5 m a la izquierda y 5 m a la derecha).\n\n"
                "Diferencia de perímetros = (2 × 7) + (2 × 5) = 14 + 10 = 24 m."
            ),
            "idea_clave": "Para encontrar una diferencia, solo importa cuánto creció cada lado, no cuánto medía al inicio.",
        },
        "reto": {
            "id": "D22-R",
            "nivel": "Reto",
            "area": "Números",
            "titulo": "Suma secreta de letras",
            "fuente": "Canguro Matemático 2015 · Nivel Benjamín #9",
            "requiere_figura": True,
            "figura_problema": "d22_reto_prob.png",
            "figura_solucion": "d22_reto_sol.png",
            "enunciado": (
                "En esta suma, letras iguales representan dígitos iguales y letras distintas "
                "representan dígitos distintos.\n\n"
                "¿Qué dígito representa la letra X?"
            ),
            "pista_papas": "Primero descubran Z: ¿qué tan grande puede ser como máximo la suma de 9 + 9 + 99?",
            "respuesta": "X = 6",
            "solucion": (
                "1) Lo máximo posible es 9 + 9 + 99 = 117, menor que 200 → ZZZ tiene que ser 111 (Z = 1).\n"
                "2) Si Y fuera 8 o menos, como máximo tendríamos 9 + 9 + 88 = 106 < 111 → ¡Y tiene que ser 9!\n"
                "3) Entonces X + X + 99 = 111 → 2X = 12 → X = 6.\n"
                "Comprobación: 6 + 6 + 99 = 111."
            ),
            "idea_clave": "Estimar el valor máximo posible (acotar) descubre al instante la primera cifra del resultado.",
        },
    },
    {
        "dia": 23,
        "semana": 4,
        "tema_semana": "Desafíos Explorador OMM",
        "facil": {
            "id": "D23-F",
            "nivel": "Calentamiento",
            "area": "Aritmética",
            "titulo": "El despiste de Raquel",
            "fuente": "Canguro Matemático 2016 · Nivel Escolar #8",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Raquel sumó varios números y obtuvo 2016.\n\n"
                "Luego notó que se equivocó y sumó 201 en lugar de 102. "
                "¿Cuál era el resultado correcto?"
            ),
            "pista_papas": "Pregúntale cuánto sumó DE MÁS por error, y si ahora debe sumar o restar esa diferencia.",
            "respuesta": "1917",
            "solucion": (
                "1) Como sumó 201 en vez de 102, se pasó por 201 − 102 = 99.\n"
                "2) Para corregir, restamos 99 a 2016 (un truco rápido: resta 100 y suma 1):\n"
                "2016 − 100 + 1 = 1917."
            ),
            "idea_clave": "Restar 99 es lo mismo que restar 100 y devolver 1: ¡un atajo genial para cálculo mental!",
        },
        "reto": {
            "id": "D23-R",
            "nivel": "Reto",
            "area": "Combinatoria",
            "titulo": "Ceros y unos en fila",
            "fuente": "Canguro Matemático 2018 · Nivel Benjamín #12",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Una computadora escribió una fila con 1000 ceros y 100 unos en algún orden.\n\n"
                "¿Cuál es la menor cantidad de dígitos seguidos que debemos tomar para estar "
                "100% seguros de que habrá dos ceros juntos?"
            ),
            "pista_papas": "Piensen en el 'peor escenario' posible: ¿cómo acomodarías los 100 unos para separar la mayor cantidad de ceros sin que nunca queden dos ceros pegados?",
            "respuesta": "202 dígitos",
            "solucion": (
                "Buscamos la cadena MÁS LARGA posible sin dos ceros juntos.\n\n"
                "Para aprovechar al máximo los 100 unos como separadores, los alternamos "
                "empezando y terminando en cero:\n"
                "0 1 0 1 0 1 ... 0 1 0\n\n"
                "Ahí usamos 100 unos y 101 ceros = 201 dígitos sin ceros seguidos.\n"
                "Con 1 dígito más (202), ¡es imposible evitar dos ceros juntos!"
            ),
            "idea_clave": "Cuando te pidan asegurar algo 'con 100% de certeza', diseña primero el peor caso posible y súmale 1.",
        },
    },
    {
        "dia": 24,
        "semana": 4,
        "tema_semana": "Desafíos Explorador OMM",
        "facil": {
            "id": "D24-F",
            "nivel": "Calentamiento",
            "area": "Números",
            "titulo": "Cortando la tira de números",
            "fuente": "Canguro Matemático 2016 · Nivel Escolar #9",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "El número 2581953764 está escrito en una tira de papel.\n\n"
                "Rubén corta la tira dos veces para obtener 3 números y sumarlos. "
                "¿Cuál es la menor suma que puede lograr?"
            ),
            "pista_papas": "Para que la suma sea chica, ¿conviene que salga un número de 5 cifras, o partir los 10 dígitos en tamaños lo más parejos posible?",
            "respuesta": "2975",
            "solucion": (
                "1) Para evitar números enormes, partimos las 10 cifras en tamaños lo más cortos posible: 3, 3 y 4 dígitos.\n"
                "2) Conviene que el número de 4 dígitos empiece con la cifra más pequeña disponible (el 1).\n"
                "3) Cortamos así: 258 | 1953 | 764.\n"
                "4) Suma: 258 + 1953 + 764 = 2975."
            ),
            "idea_clave": "En sumas mínimas, evita números con muchas cifras y coloca el dígito más pequeño en la posición de mayor valor (los miles).",
        },
        "reto": {
            "id": "D24-R",
            "nivel": "Reto",
            "area": "Aritmética",
            "titulo": "El promedio del examen",
            "fuente": "Eliminatorio Estatal OMM 2015 · Problema #17",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "En un examen, el promedio de todos los estudiantes fue 6.\n\n"
                "Exactamente el 60% aprobó, y su promedio fue 8. "
                "¿Cuál fue el promedio de los que NO aprobaron?"
            ),
            "pista_papas": "Igual que con porcentajes anteriores: imaginen que solo presentaron 10 estudiantes (6 aprobaron y 4 no).",
            "respuesta": "3",
            "solucion": (
                "Imaginemos que presentaron 10 estudiantes:\n"
                "1) Si su promedio general fue 6, sus calificaciones suman 10 × 6 = 60 puntos.\n"
                "2) Los 6 que aprobaron (60%) tuvieron promedio 8 → suman 6 × 8 = 48 puntos.\n"
                "3) Los 4 que no aprobaron suman 60 − 48 = 12 puntos.\n"
                "4) Su promedio es 12 ÷ 4 = 3."
            ),
            "idea_clave": "En problemas de promedios, piensa siempre en la SUMA total (promedio × cantidad de datos).",
        },
    },
    {
        "dia": 25,
        "semana": 4,
        "tema_semana": "Desafíos Explorador OMM",
        "facil": {
            "id": "D25-F",
            "nivel": "Calentamiento",
            "area": "Combinatoria",
            "titulo": "Las tres puertas del león",
            "fuente": "Canguro Matemático 2018 · Nivel Benjamín #10",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Un león se esconde en una de 3 habitaciones:\n"
                "• Puerta 1: 'El león está aquí'\n"
                "• Puerta 2: 'El león no está aquí'\n"
                "• Puerta 3: '2 + 2 = 2 × 3'\n\n"
                "Solo UNA nota dice la verdad. ¿En qué habitación está el león?"
            ),
            "pista_papas": "Prueben los 3 lugares uno por uno y cuenten cuántas notas quedan verdaderas en cada caso.",
            "respuesta": "En la habitación 3",
            "solucion": (
                "La Puerta 3 es claramente falsa (4 ≠ 6). Probemos los 3 casos:\n"
                "• Si está en la 1: la Puerta 1 y la Puerta 2 serían verdaderas (2 verdades, no vale).\n"
                "• Si está en la 2: las tres puertas serían falsas (0 verdades, no vale).\n"
                "• Si está en la 3: solo la Puerta 2 dice la verdad (¡exactamente 1!).\n\n"
                "El león está en la habitación 3."
            ),
            "idea_clave": "Cuando solo hay 3 posibilidades, probar cada una y descartar las que fallan es rápido y 100% seguro.",
        },
        "reto": {
            "id": "D25-R",
            "nivel": "Reto",
            "area": "Geometría",
            "titulo": "El cuadrado doblado al centro",
            "fuente": "Eliminatorio Estatal OMM 2015 · Problema #15",
            "requiere_figura": True,
            "figura_problema": "d25_reto_prob.png",
            "figura_solucion": "d25_reto_sol.png",
            "enunciado": (
                "Un cuadrado de papel se dobló llevando una esquina exactamente al centro, "
                "formando un pentágono.\n\n"
                "Las áreas del pentágono y del cuadrado son números enteros consecutivos. "
                "¿Cuál es el área del cuadrado?"
            ),
            "pista_papas": "Desdoblen mentalmente la esquina y dividan el cuadrado en 4 cuadritos iguales: ¿qué fracción del cuadrado desapareció con el doblez?",
            "respuesta": "8 cm² (o 8 unidades²)",
            "solucion": (
                "1) Al doblar la esquina al centro, la parte que se 'pierde' del área es un triángulo "
                "que mide la mitad de una cuarta parte del cuadrado, es decir, 1/8 del cuadrado.\n"
                "2) Como el área del pentágono y la del cuadrado son enteros consecutivos, su diferencia es 1.\n"
                "3) Entonces ese triangulito vale 1, y el cuadrado completo (8 triangulitos) mide 8."
            ),
            "idea_clave": "Cuando dos áreas son enteros consecutivos, la pieza que se quitó tiene área exactamente igual a 1.",
        },
    },
    {
        "dia": 26,
        "semana": 4,
        "tema_semana": "Desafíos Explorador OMM",
        "facil": {
            "id": "D26-F",
            "nivel": "Calentamiento",
            "area": "Álgebra",
            "titulo": "Las dos tarjetas de Laura",
            "fuente": "Canguro Matemático 2016 · Nivel Benjamín #2",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Laura tiene dos tarjetas con un número en cada lado. En el frente se ven un 5 y un 12.\n\n"
                "Ambas tarjetas tienen la misma suma (frente + reverso) y los 4 números suman 32. "
                "Si restas el menor del mayor de los dos números ocultos, ¿qué resultado obtienes?"
            ),
            "pista_papas": "Si los 4 números suman 32 y ambas tarjetas suman lo mismo, ¿cuánto suma cada tarjeta?",
            "respuesta": "7",
            "solucion": (
                "1) Como las dos tarjetas suman igual y juntas dan 32, cada tarjeta suma 32 ÷ 2 = 16.\n"
                "2) Detrás del 5 hay 16 − 5 = 11, y detrás del 12 hay 16 − 12 = 4.\n"
                "3) La resta es 11 − 4 = 7.\n\n"
                "Atajo genial: ¡siempre es igual a 12 − 5 = 7, sin importar el 32!"
            ),
            "idea_clave": "Si dos parejas tienen la misma suma, la diferencia atrás siempre compensa exactamente a la diferencia adelante.",
        },
        "reto": {
            "id": "D26-R",
            "nivel": "Reto",
            "area": "Números",
            "titulo": "Tres generaciones sin impares",
            "fuente": "Eliminatorio Estatal OMM 2014 · Problema #14",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Raquel notó que ni su edad, ni la de su hija, ni la de su nieta se pueden dividir "
                "exactamente entre ningún número impar mayor que 1.\n\n"
                "Si las tres edades suman 100 años, ¿cuántos años tiene la nieta?"
            ),
            "pista_papas": "Pregúntale qué números menores que 100 NO son divisibles entre 3, 5, 7, 9, 11... (¡solo puedes multiplicar por 2!).",
            "respuesta": "4 años",
            "solucion": (
                "1) Si un número no tiene ningún divisor impar mayor que 1, solo puede formarse "
                "multiplicando por 2 (potencias de 2): 1, 2, 4, 8, 16, 32, 64.\n"
                "2) Sin usar el 64, los tres más grandes suman 32 + 16 + 8 = 56 < 100, "
                "así que Raquel tiene 64 años.\n"
                "3) Faltan 36 años: la única pareja de la lista que suma 36 es 32 + 4.\n\n"
                "Las edades son 64, 32 y 4 → la nieta tiene 4 años."
            ),
            "idea_clave": "Los números que nunca se dividen entre impares mayores que 1 son justo los dobles sucesivos: 1, 2, 4, 8, 16, 32, 64...",
        },
    },
    {
        "dia": 27,
        "semana": 4,
        "tema_semana": "Desafíos Explorador OMM",
        "facil": {
            "id": "D27-F",
            "nivel": "Calentamiento",
            "area": "Geometría",
            "titulo": "De rectángulo a cuadrado",
            "fuente": "Eliminatorio Estatal OMM 2014 · Problema #2",
            "requiere_figura": True,
            "figura_problema": "d27_facil_prob.png",
            "figura_solucion": "d27_facil_sol.png",
            "enunciado": (
                "Si cortamos un rectángulo por la mitad y ponemos una pieza encima de la otra, "
                "obtenemos un cuadrado de área 144 cm².\n\n"
                "¿Cuál era el perímetro del rectángulo original?"
            ),
            "pista_papas": "Vayan de atrás para adelante: ¿qué número por sí mismo da 144? Luego 'desarmen' el cuadrado volviendo a poner las mitades lado a lado.",
            "respuesta": "60 cm",
            "solucion": (
                "1) Como 12 × 12 = 144, el cuadrado mide 12 cm de lado.\n"
                "2) Como salió de apilar dos mitades iguales, cada pieza mide 12 cm de largo y 6 cm de alto.\n"
                "3) Al ponerlas lado a lado de nuevo, el rectángulo original mide 24 cm × 6 cm.\n"
                "4) Perímetro = 24 + 24 + 6 + 6 = 60 cm."
            ),
            "idea_clave": "Trabajar 'en reversa' (del resultado final al inicio) desarma muchos problemas geométricos.",
        },
        "reto": {
            "id": "D27-R",
            "nivel": "Reto",
            "area": "Álgebra",
            "titulo": "El cofre de los piratas",
            "fuente": "Eliminatorio Estatal OMM 2014 · Problema #17",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Varios piratas repartieron un cofre de monedas en partes iguales.\n"
                "• Con 50 monedas menos, cada uno habría recibido 5 menos.\n"
                "• Con 4 piratas menos, cada uno habría recibido 10 más.\n\n"
                "¿Cuántas monedas había en el cofre?"
            ),
            "pista_papas": "Empiecen por la primera pista: si quitar 50 monedas le quita 5 a cada pirata, ¿cuántos piratas hay?",
            "respuesta": "150 monedas",
            "solucion": (
                "1) Quitar 50 monedas quita 5 a cada pirata → hay 50 ÷ 5 = 10 piratas.\n"
                "2) Si hubiera 4 piratas menos (quedarían 6), cada uno recibiría 10 monedas extra: "
                "6 × 10 = 60 monedas.\n"
                "3) Esas 60 monedas eran la parte de los 4 piratas que salieron → cada pirata tenía 60 ÷ 4 = 15 monedas.\n"
                "4) Total: 10 × 15 = 150 monedas."
            ),
            "idea_clave": "Cuando un problema tiene dos escenarios hipotéticos, resuelve primero el más sencillo para descubrir el número de personas.",
        },
    },
    {
        "dia": 28,
        "semana": 4,
        "tema_semana": "Desafíos Explorador OMM",
        "facil": {
            "id": "D28-F",
            "nivel": "Calentamiento",
            "area": "Números",
            "titulo": "Los triates y su hermano Pablo",
            "fuente": "Canguro Matemático 2016 · Nivel Benjamín #7",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Tomás, Laureano y Joaquín son triates. Su hermano Pablo es 3 años mayor que ellos.\n\n"
                "¿Cuál de estos números puede ser la suma de las edades de los cuatro?\n"
                "A) 27   B) 28   C) 29   D) 30   E) 40"
            ),
            "pista_papas": "Si le quitamos a Pablo sus 3 años de ventaja, ¡los cuatro tendrían la misma edad! ¿De qué número debe ser múltiplo el resultado?",
            "respuesta": "A) 27",
            "solucion": (
                "Si restamos los 3 años extra de Pablo, las 4 edades quedarían iguales, "
                "así que (suma − 3) debe dividirse exactamente entre 4.\n\n"
                "Probamos: 27 − 3 = 24 (¡sí es múltiplo de 4! Los triates tienen 6 y Pablo 9).\n"
                "Con 28, 29, 30 y 40 al restar 3 obtenemos 25, 26, 27 y 37 (ninguno se divide entre 4).\n"
                "(Ojo: 6+6+6+9 = 27)."
            ),
            "idea_clave": "Igualar las cantidades quitando la ventaja convierte el problema en buscar un múltiplo exacto.",
        },
        "reto": {
            "id": "D28-R",
            "nivel": "Reto",
            "area": "Aritmética",
            "titulo": "La máquina de canicas",
            "fuente": "Eliminatorio Estatal OMM 2016 · Problema #14",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Una máquina de canicas empieza vacía. Por cada moneda eliges un botón:\n"
                "• Botón A: agrega 16 canicas.\n"
                "• Botón B: aumenta en 50% (la mitad más) las canicas que ya tienes.\n\n"
                "¿Cuál es el máximo de canicas que puedes lograr con 5 monedas?"
            ),
            "pista_papas": "En cada moneda comparen cuántas canicas te regala el Botón A (+16) contra el Botón B (la mitad de lo que llevas).",
            "respuesta": "108 canicas",
            "solucion": (
                "En cada paso conviene apretar el botón que sume MÁS canicas:\n"
                "• Moneda 1: A → 16 (B daría 0).\n"
                "• Moneda 2: A (+16) → 32 (B solo daría +8).\n"
                "• Moneda 3: A o B dan +16 → 48.\n"
                "• Moneda 4: B (+24, la mitad de 48) → 72.\n"
                "• Moneda 5: B (+36, la mitad de 72) → 108 canicas."
            ),
            "idea_clave": "Usa primero la suma fija para crecer rápido y deja el porcentaje multiplicador para el final, cuando ya tienes mucho.",
        },
    },
    {
        "dia": 29,
        "semana": 4,
        "tema_semana": "Desafíos Explorador OMM",
        "facil": {
            "id": "D29-F",
            "nivel": "Calentamiento",
            "area": "Combinatoria",
            "titulo": "Tres canguros sin vecinos",
            "fuente": "Canguro Matemático 2015 · Nivel Benjamín #10",
            "requiere_figura": True,
            "figura_problema": "d29_facil_prob.png",
            "figura_solucion": "d29_facil_sol.png",
            "enunciado": (
                "¿De cuántas maneras se pueden colocar 3 canguros iguales en tres cuadritos "
                "de esta fila de 7, de modo que nunca queden dos canguros vecinos?"
            ),
            "pista_papas": "Numeren los cuadritos del 1 al 7 y hagan una lista ordenada empezando con el primer canguro en el 1, luego en el 2, luego en el 3.",
            "respuesta": "10 maneras",
            "solucion": (
                "Numerando del 1 al 7, listamos en orden creciente sin números consecutivos:\n"
                "• Empezando en 1: (1,3,5), (1,3,6), (1,3,7), (1,4,6), (1,4,7), (1,5,7) → 6.\n"
                "• Empezando en 2: (2,4,6), (2,4,7), (2,5,7) → 3.\n"
                "• Empezando en 3: (3,5,7) → 1.\n\n"
                "Total: 6 + 3 + 1 = 10 maneras."
            ),
            "idea_clave": "Numerar las casillas y listar en orden ascendente garantiza contar todo sin repetir ni olvidar casos.",
        },
        "reto": {
            "id": "D29-R",
            "nivel": "Reto",
            "area": "Álgebra",
            "titulo": "La carrera de Tomás y Juan",
            "fuente": "Eliminatorio Estatal OMM 2016 · Problema #6",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "En una carrera sin empates, llegaron tantos corredores antes que Tomás como después de él. "
                "Antes que Juan llegaron el triple que después de él.\n\n"
                "Si hubo 10 corredores entre Tomás y Juan, ¿cuántos corrieron en total?"
            ),
            "pista_papas": "Dibujen la fila de llegada: Tomás está justo a la mitad, y Juan está a tres cuartos del recorrido. ¿Qué fracción de los demás corredores hay entre ellos?",
            "respuesta": "45 corredores",
            "solucion": (
                "Si quitamos a Tomás (o miramos a los otros corredores), Tomás tiene 1/2 adelante y 1/2 atrás; "
                "Juan tiene 3/4 adelante y 1/4 atrás.\n\n"
                "Entre la marca de Tomás (2/4) y la de Juan (3/4) hay 1/4 del total menos 1: "
                "son los 10 corredores intermedios más Juan (o Tomás) = 11 lugares.\n"
                "Si 1/4 de (total − 1) es 11, entonces total − 1 = 44 → 45 corredores.\n\n"
                "Comprobación: Tomás es el 23° (22 antes, 22 después); Juan es el 34° (33 antes = 3 × 11 después)."
            ),
            "idea_clave": "Dibujar las posiciones en una línea (mitad y tres cuartos) vuelve visual un problema que parecía de puro texto.",
        },
    },
    {
        "dia": 30,
        "semana": 4,
        "tema_semana": "Desafíos Explorador OMM",
        "facil": {
            "id": "D30-F",
            "nivel": "Calentamiento",
            "area": "Álgebra",
            "titulo": "Cuatro pelotas en la balanza",
            "fuente": "Canguro Matemático 2018 · Nivel Escolar #7",
            "requiere_figura": True,
            "figura_problema": "d30_facil_prob.png",
            "figura_solucion": "d30_facil_sol.png",
            "enunciado": (
                "Las pelotas A, B, C y D pesan 100 g, 200 g, 300 g y 400 g (en algún orden). "
                "Con estas dos balanzas equilibradas, ¿qué afirmación es SIEMPRE cierta?\n\n"
                "A) A pesa 100 g   B) A pesa 300 g   C) A es el doble de B   D) A es el doble de D"
            ),
            "pista_papas": "Como las cuatro juntas pesan 1000 g y la primera balanza está equilibrada, ¿cuánto pesa cada platillo? Hay DOS soluciones válidas: ¡encuentren ambas!",
            "respuesta": "D) A pesa el doble que D",
            "solucion": (
                "1) Total = 100+200+300+400 = 1000 g → en la 1ª balanza, A+B = C+D = 500 g.\n"
                "2) En la 2ª balanza, C = B+D, así que C es 300 g o 400 g.\n"
                "• Caso 1 (C=300): D=200, B=100, A=400 → A es el doble de D.\n"
                "• Caso 2 (C=400): D=100, B=300, A=200 → ¡A también es el doble de D!"
            ),
            "idea_clave": "Cuando existen dos soluciones posibles, la afirmación verdadera es la que se cumple en AMBOS casos.",
        },
        "reto": {
            "id": "D30-R",
            "nivel": "Reto",
            "area": "Combinatoria",
            "titulo": "El teléfono incompleto",
            "fuente": "Eliminatorio Estatal OMM 2015 · Problema #29",
            "requiere_figura": False,
            "figura_problema": "",
            "figura_solucion": "",
            "enunciado": (
                "Anoté el teléfono de un amigo como 142709, pero en mi ciudad los números tienen 7 cifras.\n\n"
                "Olvidé qué dígito falta (del 0 al 9) y en qué posición iba. "
                "¿Cuántos números distintos debo probar como máximo para asegurar comunicarme?"
            ),
            "pista_papas": "Primero cuenta espacios (7 lugares × 10 dígitos = 70), pero ¡cuidado!: insertar un '1' antes del 1 o después del 1 da exactamente el mismo número (1142709).",
            "respuesta": "64 números",
            "solucion": (
                "1) Hay 7 espacios donde insertar el dígito faltante (_1_4_2_7_0_9_) y 10 dígitos posibles (0 al 9): "
                "7 × 10 = 70 opciones.\n"
                "2) Pero al duplicar cualquiera de los 6 dígitos ya escritos, ponerlo a su izquierda o a su derecha "
                "genera el MISMO número (1142709, 1442709, 1422709, 1427709, 1427009 y 1427099).\n"
                "3) Restamos esos 6 repetidos: 70 − 6 = 64 números distintos."
            ),
            "idea_clave": "A veces lo más fácil es contar de más con una regla simple y luego restar exactamente los casos repetidos.",
        },
    },
]

# Validaciones automaticas de calidad y balance
assert len(DIAS) == 30, f"Se esperaban 30 dias, hay {len(DIAS)}"

areas_f, areas_r = {}, {}
fuentes = set()
fig_count = 0

for d in DIAS:
    f, r = d["facil"], d["reto"]
    assert f["area"] != r["area"], f"Dia {d['dia']} repite area {f['area']}"
    areas_f[f["area"]] = areas_f.get(f["area"], 0) + 1
    areas_r[r["area"]] = areas_r.get(r["area"], 0) + 1
    assert f["fuente"] not in fuentes, f"Fuente duplicada: {f['fuente']}"
    fuentes.add(f["fuente"])
    assert r["fuente"] not in fuentes, f"Fuente duplicada: {r['fuente']}"
    fuentes.add(r["fuente"])
    for p in (f, r):
        if p["requiere_figura"]:
            fig_count += 1
            assert p["figura_problema"] and p["figura_solucion"]
        assert len(p["enunciado"]) <= 340, f"{p['id']} enunciado muy largo ({len(p['enunciado'])})"

# Verificacion matematica especial: Dia 28 Facil (6+6+6+9 = 27! Ojo: en bensol16.pdf pusieron "8 y 11" por errata suya: 8+8+8+11=35! Bien cachado!!)
assert 6 + 6 + 6 + 9 == 27 and 9 - 6 == 3

with open("banco_problemas/banco_30_dias.json", "w", encoding="utf-8") as fp:
    json.dump(DIAS, fp, ensure_ascii=False, indent=2)

print("OK: banco_problemas/banco_30_dias.json generado y validado.")
print("Distribucion Facil:", areas_f)
print("Distribucion Reto :", areas_r)
print(f"Total problemas: {len(DIAS)*2} | Con figura: {fig_count} | Solo texto: {len(DIAS)*2 - fig_count}")
