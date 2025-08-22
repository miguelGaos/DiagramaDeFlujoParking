def crear_html_diagrama():
    contenido_html = """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Diagrama de Flujo - Parking de Miguelinho</title>
    <script src="https://cdn.jsdelivr.net/npm/mermaid@10.9.4/dist/mermaid.min.js"></script>
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        
        body {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            color: #333;
            line-height: 1.6;
            padding: 20px;
            min-height: 100vh;
        }
        
        .container {
            max-width: 1100px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
            overflow: hidden;
        }
        
        header {
            background: #1e3a8a;
            color: white;
            padding: 20px;
            text-align: center;
        }
        
        h1 {
            font-size: 1.8rem;
            margin-bottom: 10px;
        }
        
        .subtitle {
            font-size: 1rem;
            opacity: 0.9;
        }
        
        .content {
            padding: 20px;
            display: flex;
            flex-direction: column;
            gap: 20px;
        }
        
        .card {
            background: #f9fafb;
            border-radius: 10px;
            padding: 15px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
        }
        
        h2 {
            color: #1e3a8a;
            margin-bottom: 15px;
            padding-bottom: 10px;
            border-bottom: 2px solid #e5e7eb;
            font-size: 1.3rem;
        }
        
        .diagram-container {
            background: white;
            border-radius: 10px;
            padding: 15px;
            overflow: auto;
            min-height: 500px;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        
        .mermaid {
            font-size: 14px;
            width: 100%;
            min-height: 480px;
        }
        
        .info-box {
            background: #e6f7ff;
            border-left: 4px solid #1e40af;
            padding: 12px;
            margin: 12px 0;
            border-radius: 0 8px 8px 0;
            font-size: 0.9rem;
        }
        
        .btn {
            display: inline-block;
            background: #1e3a8a;
            color: white;
            padding: 10px 20px;
            border-radius: 6px;
            text-decoration: none;
            font-weight: 600;
            margin-top: 12px;
            transition: background 0.3s;
            border: none;
            cursor: pointer;
            font-size: 0.9rem;
        }
        
        .btn:hover {
            background: #2563eb;
        }
        
        footer {
            text-align: center;
            padding: 15px;
            background: #f1f5f9;
            color: #64748b;
            font-size: 0.85rem;
        }
        
        .hidden {
            display: none;
        }
        
        pre {
            white-space: pre-wrap;
            word-break: break-word;
            background: #f8f8f8;
            padding: 12px;
            border-radius: 5px;
            overflow-x: auto;
            font-size: 0.85rem;
        }
        
        .controls {
            display: flex;
            gap: 8px;
            margin-bottom: 12px;
        }
        
        .zoom-btn {
            padding: 6px 12px;
            background: #e5e7eb;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            font-size: 0.9rem;
        }
        
        .zoom-btn:hover {
            background: #d1d5db;
        }
        
        ul {
            padding-left: 20px;
            margin: 10px 0;
        }
        
        li {
            margin-bottom: 8px;
            font-size: 0.9rem;
        }
        
        .menu-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
            gap: 10px;
            margin: 15px 0;
        }
        
        .menu-item {
            background: #edf2ff;
            padding: 10px;
            border-radius: 6px;
            border-left: 4px solid #3b82f6;
        }
        
        .menu-key {
            font-weight: bold;
            color: #1e40af;
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>Parking de Miguelinho</h1>
            <p class="subtitle">Sistema de Gestión de Aparcamiento - Diagrama de Flujo</p>
        </header>
        
        <div class="content">
            <div class="card">
                <h2>Diagrama de Flujo Estructurado</h2>
                <div class="controls">
                    <button class="zoom-btn" onclick="zoomIn()">+ Zoom</button>
                    <button class="zoom-btn" onclick="zoomOut()">- Zoom</button>
                    <button class="zoom-btn" onclick="resetZoom()">Reset Zoom</button>
                </div>
                <div class="diagram-container">
                    <div class="mermaid">
flowchart TD
    A([Inicio]) --> B[Inicializar matriz 8x5]
    B --> C[Mostrar menú principal]
    C --> D{Leer opción}
    
    D -->|s| Z([Fin])
    D -->|1| O1[Mostrar estado plantas]
    D -->|2| O2[Aparcar coche]
    D -->|3| O3[Sacar coche]
    D -->|4| O4[Mostrar plantas libres]
    D -->|5| O5[Mostrar planta más vacía]
    D -->|6| O6[Mostrar total coches]
    D -->|7| O7[Mantenimiento planta]
    D -->|8| O8[Mostrar % ocupación]
    D -->|9| O9[Mostrar no reservadas]
    D -->|*| ERR[Opción inválida]
    
    O1 --> C
    O4 --> C
    O5 --> C
    O6 --> C
    O8 --> C
    O9 --> C
    ERR --> C

    O2 --> P2[Seleccionar planta]
    P2 --> V2{¿Planta válida?}
    V2 -->|No| E2[Error: Planta inválida]
    V2 -->|Sí| D2{¿Espacio libre?}
    D2 -->|No| L2[Planta llena]
    D2 -->|Sí| A2[Ocupar plaza]
    E2 --> C
    L2 --> C
    A2 --> C

    O3 --> P3[Seleccionar planta]
    P3 --> V3{¿Planta válida?}
    V3 -->|No| E3[Error: Planta inválida]
    V3 -->|Sí| C3{¿Hay coche?}
    C3 -->|No| N3[No hay coches]
    C3 -->|Sí| L3[Liberar plaza]
    L3 --> R3[Vehículo retirado]
    E3 --> C
    N3 --> C
    R3 --> C

    O7 --> P7[Seleccionar planta]
    P7 --> V7{¿Planta válida?}
    V7 -->|No| E7[Error: Planta inválida]
    V7 -->|Sí| M7[Vaciar y redistribuir]
    E7 --> C
    M7 --> C
                    </div>
                </div>
                
                <div class="info-box">
                    <p><strong>Nota:</strong> Diagrama de flujo estructurado del sistema de parking. Usa los botones de zoom para ajustar el tamaño.</p>
                </div>
            </div>
            
            <div class="card">
                <h2>Opciones del Menú</h2>
                
                <div class="menu-grid">
                    <div class="menu-item"><span class="menu-key">Opción 1:</span> Estado plantas</div>
                    <div class="menu-item"><span class="menu-key">Opción 2:</span> Aparcar coche</div>
                    <div class="menu-item"><span class="menu-key">Opción 3:</span> Sacar coche</div>
                    <div class="menu-item"><span class="menu-key">Opción 4:</span> Plantas libres</div>
                    <div class="menu-item"><span class="menu-key">Opción 5:</span> Planta más vacía</div>
                    <div class="menu-item"><span class="menu-key">Opción 6:</span> Total coches</div>
                    <div class="menu-item"><span class="menu-key">Opción 7:</span> Mantenimiento</div>
                    <div class="menu-item"><span class="menu-key">Opción 8:</span> % Ocupación</div>
                    <div class="menu-item"><span class="menu-key">Opción 9:</span> No reservadas</div>
                    <div class="menu-item"><span class="menu-key">Opción s:</span> Salir sistema</div>
                </div>
                
                <h3>Descripción del Proceso</h3>
                <ul>
                    <li>El sistema inicia creando una matriz de 8 plantas con 5 plazas cada una</li>
                    <li>Muestra un menú con las diferentes opciones de gestión</li>
                    <li>Según la opción seleccionada, ejecuta el proceso correspondiente</li>
                    <li>Después de cada operación, vuelve al menú principal</li>
                    <li>La opción 's' permite salir del sistema</li>
                </ul>
                
                <button class="btn" onclick="showCode()">Ver Código del Diagrama</button>
            </div>
        </div>
        
        <div id="codeSection" class="hidden">
            <div class="card">
                <h2>Código Mermaid</h2>
                <pre id="graphDefinition">
flowchart TD
    A([Inicio]) --> B[Inicializar matriz 8x5]
    B --> C[Mostrar menú principal]
    C --> D{Leer opción}
    
    D -->|s| Z([Fin])
    D -->|1| O1[Mostrar estado plantas]
    D -->|2| O2[Aparcar coche]
    D -->|3| O3[Sacar coche]
    D -->|4| O4[Mostrar plantas libres]
    D -->|5| O5[Mostrar planta más vacía]
    D -->|6| O6[Mostrar total coches]
    D -->|7| O7[Mantenimiento planta]
    D -->|8| O8[Mostrar % ocupación]
    D -->|9| O9[Mostrar no reservadas]
    D -->|*| ERR[Opción inválida]
    
    O1 --> C
    O4 --> C
    O5 --> C
    O6 --> C
    O8 --> C
    O9 --> C
    ERR --> C

    O2 --> P2[Seleccionar planta]
    P2 --> V2{¿Planta válida?}
    V2 -->|No| E2[Error: Planta inválida]
    V2 -->|Sí| D2{¿Espacio libre?}
    D2 -->|No| L2[Planta llena]
    D2 -->|Sí| A2[Ocupar plaza]
    E2 --> C
    L2 --> C
    A2 --> C

    O3 --> P3[Seleccionar planta]
    P3 --> V3{¿Planta válida?}
    V3 -->|No| E3[Error: Planta inválida]
    V3 -->|Sí| C3{¿Hay coche?}
    C3 -->|No| N3[No hay coches]
    C3 -->|Sí| L3[Liberar plaza]
    L3 --> R3[Vehículo retirado]
    E3 --> C
    N3 --> C
    R3 --> C

    O7 --> P7[Seleccionar planta]
    P7 --> V7{¿Planta válida?}
    V7 -->|No| E7[Error: Planta inválida]
    V7 -->|Sí| M7[Vaciar y redistribuir]
    E7 --> C
    M7 --> C
                </pre>
                <button class="btn" onclick="hideCode()">Ocultar Código</button>
            </div>
        </div>
        
        <footer>
            <p>Diagrama de Flujo - Parking de Miguelinho | Compatible con Mermaid v10.9.4</p>
        </footer>
    </div>

    <script>
        // Configuración de Mermaid
        mermaid.initialize({
            startOnLoad: true,
            theme: 'default',
            securityLevel: 'loose',
            flowchart: {
                useMaxWidth: false,
                htmlLabels: true,
                curve: 'basis'
            }
        });
        
        let currentZoom = 1;
        const diagram = document.querySelector('.mermaid');
        
        function zoomIn() {
            if (currentZoom < 1.5) {
                currentZoom += 0.1;
                diagram.style.transform = scale(${currentZoom});
            }
        }
        
        function zoomOut() {
            if (currentZoom > 0.7) {
                currentZoom -= 0.1;
                diagram.style.transform = scale(${currentZoom});
            }
        }
        
        function resetZoom() {
            currentZoom = 1;
            diagram.style.transform = 'scale(1)';
        }
        
        function showCode() {
            document.getElementById('codeSection').classList.remove('hidden');
        }
        
        function hideCode() {
            document.getElementById('codeSection').classList.add('hidden');
        }
    </script>
</body>
</html>"""

    with open("diagrama_parking_miguelinho.html", "w", encoding="utf-8") as f:
        f.write(contenido_html)
    
    print("Archivo HTML creado exitosamente: diagrama_parking_miguelinho.html")
    print("Abre este archivo en tu navegador para ver el diagrama.")

if __name__ == "__main__":
    crear_html_diagrama()