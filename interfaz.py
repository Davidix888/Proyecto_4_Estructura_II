import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from gestor_claves import GestorClaves
from cifrador import Cifrador
from firmador import Firmador

class AplicacionCriptoColorida:
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 Cifrado Asimétrico y Firma Digital")
        self.root.geometry("950x750")
        self.root.configure(bg='#2c3e50')  # Fondo azul oscuro
        
        # Configurar tema de colores
        self.setup_colors()
        
        # Inicializar módulos
        self.gestor_claves = GestorClaves()
        self.cifrador = Cifrador(self.gestor_claves)
        self.firmador = Firmador(self.gestor_claves)
        
        self.crear_interfaz_colorida()
    
    def setup_colors(self):
        """Configura la paleta de colores moderna"""
        self.colors = {
            'primary': '#3498db',      # Azul principal
            'secondary': '#2ecc71',    # Verde éxito
            'accent': '#e74c3c',       # Rojo/accent
            'warning': '#f39c12',      # Naranja advertencia
            'dark_bg': '#2c3e50',      # Fondo oscuro
            'light_bg': '#34495e',     # Fondo claro
            'text_light': '#ecf0f1',   # Texto claro
            'text_dark': '#2c3e50',    # Texto oscuro
            'success_bg': '#d5f4e6',   # Fondo éxito
            'error_bg': '#fadbd8',     # Fondo error
            'header_bg': '#1abc9c',    # Encabezados
        }
        
        # Configurar estilos personalizados
        style = ttk.Style()
        
        # Configurar el tema
        style.theme_use('clam')
        
        # Configurar colores de los widgets
        style.configure('TFrame', background=self.colors['dark_bg'])
        style.configure('TLabel', background=self.colors['dark_bg'], foreground=self.colors['text_light'])
        style.configure('TLabelframe', background=self.colors['dark_bg'], foreground=self.colors['text_light'])
        style.configure('TLabelframe.Label', background=self.colors['dark_bg'], foreground=self.colors['text_light'])
        style.configure('TNotebook', background=self.colors['dark_bg'])
        style.configure('TNotebook.Tab', 
                       background=self.colors['light_bg'],
                       foreground=self.colors['text_light'],
                       padding=[10, 5])
        
        # Estilo para botones principales (CORREGIDO)
        style.configure('Primary.TButton',
                       background=self.colors['primary'],
                       foreground=self.colors['text_light'])
        
        # Estilo para botones de éxito
        style.configure('Success.TButton',
                       background=self.colors['secondary'],
                       foreground=self.colors['text_light'])
        
        # Estilo para botones de advertencia
        style.configure('Warning.TButton',
                       background=self.colors['warning'],
                       foreground=self.colors['text_light'])
        
        # Estilo para botones de peligro
        style.configure('Danger.TButton',
                       background=self.colors['accent'],
                       foreground=self.colors['text_light'])
        
        # Estilo para el header
        style.configure('Header.TFrame', background=self.colors['header_bg'])
    
    def crear_interfaz_colorida(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.pack(fill='both', expand=True)
        
        # Header con color
        header_frame = tk.Frame(main_frame, bg=self.colors['header_bg'])
        header_frame.pack(fill='x', pady=(0, 15))
        
        # Título principal
        title_label = tk.Label(header_frame, 
                              text="🔐 APLICACIÓN DE CIFRADO ASIMÉTRICO", 
                              font=('Arial', 16, 'bold'),
                              bg=self.colors['header_bg'],
                              fg='white',
                              padx=20,
                              pady=15)
        title_label.pack(fill='x')
        
        # Subtítulo
        subtitle_label = tk.Label(header_frame,
                                 text="Cifrado RSA • Firmas Digitales • Seguridad Avanzada",
                                 font=('Arial', 10),
                                 bg=self.colors['header_bg'],
                                 fg='white',
                                 pady=5)
        subtitle_label.pack(fill='x')
        
        # Notebook con pestañas coloridas
        notebook = ttk.Notebook(main_frame)
        
        # Crear pestañas con colores
        tab_claves = self.crear_tab_claves(notebook)
        tab_cifrado = self.crear_tab_cifrado(notebook)
        tab_firma = self.crear_tab_firma(notebook)
        
        notebook.add(tab_claves, text="🔑 GESTIÓN DE CLAVES")
        notebook.add(tab_cifrado, text="📝 CIFRADO/DESCIFRADO")
        notebook.add(tab_firma, text="✍️ FIRMA DIGITAL")
        notebook.pack(fill='both', expand=True)
        
        # Barra de estado con color
        self.status_bar = tk.Label(main_frame, 
                                  text="🚀 Listo para comenzar - Genera o carga tus claves para empezar",
                                  relief='sunken',
                                  bg=self.colors['primary'],
                                  fg='white',
                                  font=('Arial', 9))
        self.status_bar.pack(fill='x', pady=(10, 0))
    
    def crear_tab_claves(self, notebook):
        tab = ttk.Frame(notebook, padding="15")
        
        # Panel de estado de claves con colores
        status_frame = ttk.LabelFrame(tab, text="📊 ESTADO DE LAS CLAVES", padding="15")
        status_frame.pack(fill='x', pady=(0, 15))
        
        # Estado clave pública
        status_publica_frame = tk.Frame(status_frame, bg=self.colors['light_bg'])
        status_publica_frame.pack(fill='x', pady=5, padx=5)
        
        tk.Label(status_publica_frame, text="Clave Pública:", 
                font=('Arial', 10, 'bold'),
                bg=self.colors['light_bg'],
                fg=self.colors['text_light']).pack(side='left')
        
        self.status_publica = tk.Label(status_publica_frame, 
                                      text="❌ No cargada",
                                      font=('Arial', 10, 'bold'),
                                      bg=self.colors['light_bg'],
                                      fg=self.colors['accent'])
        self.status_publica.pack(side='left', padx=(10, 0))
        
        # Estado clave privada
        status_privada_frame = tk.Frame(status_frame, bg=self.colors['light_bg'])
        status_privada_frame.pack(fill='x', pady=5, padx=5)
        
        tk.Label(status_privada_frame, text="Clave Privada:", 
                font=('Arial', 10, 'bold'),
                bg=self.colors['light_bg'],
                fg=self.colors['text_light']).pack(side='left')
        
        self.status_privada = tk.Label(status_privada_frame, 
                                      text="❌ No cargada",
                                      font=('Arial', 10, 'bold'),
                                      bg=self.colors['light_bg'],
                                      fg=self.colors['accent'])
        self.status_privada.pack(side='left', padx=(10, 0))
        
        # Panel de acciones con botones coloridos
        actions_frame = ttk.LabelFrame(tab, text="🎯 ACCIONES PRINCIPALES", padding="15")
        actions_frame.pack(fill='x', pady=(0, 15))
        
        # Fila 1: Generación
        gen_frame = ttk.Frame(actions_frame)
        gen_frame.pack(fill='x', pady=8)
        ttk.Button(gen_frame, text="🔄 GENERAR NUEVO PAR DE CLAVES", 
                  command=self.generar_claves, 
                  style='Primary.TButton').pack(side='left', padx=(0, 10))
        
        # Fila 2: Guardado
        save_frame = ttk.Frame(actions_frame)
        save_frame.pack(fill='x', pady=8)
        ttk.Button(save_frame, text="💾 GUARDAR CLAVE PÚBLICA", 
                  command=self.guardar_clave_publica,
                  style='Success.TButton').pack(side='left', padx=(0, 10))
        ttk.Button(save_frame, text="💾 GUARDAR CLAVE PRIVADA", 
                  command=self.guardar_clave_privada,
                  style='Success.TButton').pack(side='left')
        
        # Fila 3: Carga
        load_frame = ttk.Frame(actions_frame)
        load_frame.pack(fill='x', pady=8)
        ttk.Button(load_frame, text="📂 CARGAR CLAVE PÚBLICA", 
                  command=self.cargar_clave_publica,
                  style='Warning.TButton').pack(side='left', padx=(0, 10))
        ttk.Button(load_frame, text="📂 CARGAR CLAVE PRIVADA", 
                  command=self.cargar_clave_privada,
                  style='Warning.TButton').pack(side='left')
        
        # Información detallada con fondo diferente
        info_frame = ttk.LabelFrame(tab, text="📋 INFORMACIÓN DETALLADA", padding="15")
        info_frame.pack(fill='both', expand=True)
        
        self.info_claves = scrolledtext.ScrolledText(info_frame, 
                                                    height=15, 
                                                    font=('Consolas', 9),
                                                    bg='#f8f9fa',
                                                    fg='#2c3e50',
                                                    relief='solid',
                                                    borderwidth=1)
        self.info_claves.pack(fill='both', expand=True)
        
        texto_bienvenida = """🎉 BIENVENIDO A LA APLICACIÓN DE CRIPTOGRAFÍA

📋 FLUJO RECOMENDADO:

1. 🔑 GENERAR CLAVES - Crea un nuevo par de claves RSA
2. 💾 GUARDAR CLAVES - Almacena tus claves en archivos .pem
3. 🔒 CIFRAR - Usa la clave pública para cifrar mensajes
4. 🔓 DESCIFRAR - Usa la clave privada para descifrar
5. ✍️ FIRMAR - Firma documentos con tu clave privada
6. ✅ VERIFICAR - Valida firmas con la clave pública

⚡ CARACTERÍSTICAS:
• Algoritmo: RSA-2048
• Cifrado: OAEP con SHA-256
• Firmas: PSS con SHA-256
• Formato: PEM estándar

🔒 TUS CLAVES PRIVADAS NUNCA SALEN DE TU EQUIPO"""
        
        self.info_claves.insert(1.0, texto_bienvenida)
        
        return tab
    
    def crear_tab_cifrado(self, notebook):
        tab = ttk.Frame(notebook, padding="15")
        
        # Entrada de texto con estilo
        input_frame = ttk.LabelFrame(tab, text="📥 TEXTO DE ENTRADA", padding="15")
        input_frame.pack(fill='x', pady=(0, 15))
        
        self.texto_original = scrolledtext.ScrolledText(input_frame, 
                                                       height=8, 
                                                       font=('Arial', 10),
                                                       bg='white',
                                                       fg='black',
                                                       relief='solid',
                                                       borderwidth=1)
        self.texto_original.pack(fill='x')
        
        # Botones de archivo y contador
        file_frame = ttk.Frame(input_frame)
        file_frame.pack(fill='x', pady=10)
        
        ttk.Button(file_frame, text="📁 CARGAR ARCHIVO", 
                  command=self.cargar_archivo_cifrado,
                  style='Primary.TButton').pack(side='left', padx=(0, 10))
        
        ttk.Button(file_frame, text="🧹 LIMPIAR TODO", 
                  command=self.limpiar_cifrado,
                  style='Warning.TButton').pack(side='left')
        
        # Contador de caracteres
        self.contador_entrada = tk.Label(file_frame, 
                                        text="📊 Caracteres: 0",
                                        font=('Arial', 9),
                                        bg=self.colors['light_bg'],
                                        fg=self.colors['text_light'])
        self.contador_entrada.pack(side='right')
        self.texto_original.bind('<KeyRelease>', self.actualizar_contador)
        
        # Botones de acción grandes y coloridos
        action_frame = ttk.Frame(tab)
        action_frame.pack(fill='x', pady=15)
        
        ttk.Button(action_frame, text="🔒 CIFRAR MENSAJE", 
                  command=self.cifrar_texto, 
                  style='Success.TButton').pack(side='left', padx=(0, 20))
        
        ttk.Button(action_frame, text="🔓 DESCIFRAR MENSAJE", 
                  command=self.descifrar_texto, 
                  style='Primary.TButton').pack(side='left')
        
        # Resultados en paneles con colores
        results_frame = ttk.LabelFrame(tab, text="📊 RESULTADOS", padding="10")
        results_frame.pack(fill='both', expand=True)
        
        # Frame para los dos paneles de resultados
        results_container = ttk.Frame(results_frame)
        results_container.pack(fill='both', expand=True)
        
        # Texto cifrado
        cifrado_frame = ttk.LabelFrame(results_container, text="🔐 TEXTO CIFRADO (Base64)")
        cifrado_frame.pack(side='left', fill='both', expand=True, padx=(0, 5))
        
        self.texto_cifrado = scrolledtext.ScrolledText(cifrado_frame, 
                                                      height=8, 
                                                      font=('Consolas', 8),
                                                      bg='#fff3cd',
                                                      fg='#856404',
                                                      relief='solid',
                                                      borderwidth=1)
        self.texto_cifrado.pack(fill='both', expand=True)
        
        # Texto descifrado
        descifrado_frame = ttk.LabelFrame(results_container, text="📝 TEXTO DESCIFRADO")
        descifrado_frame.pack(side='right', fill='both', expand=True, padx=(5, 0))
        
        self.texto_descifrado = scrolledtext.ScrolledText(descifrado_frame, 
                                                         height=8, 
                                                         font=('Arial', 10),
                                                         bg='#d1ecf1',
                                                         fg='#0c5460',
                                                         relief='solid',
                                                         borderwidth=1)
        self.texto_descifrado.pack(fill='both', expand=True)
        
        return tab
    
    def crear_tab_firma(self, notebook):
        tab = ttk.Frame(notebook, padding="15")
        
        # Documento a firmar
        doc_frame = ttk.LabelFrame(tab, text="📄 DOCUMENTO A FIRMAR/VERIFICAR", padding="15")
        doc_frame.pack(fill='x', pady=(0, 15))
        
        self.texto_firmar = scrolledtext.ScrolledText(doc_frame, 
                                                     height=8, 
                                                     font=('Arial', 10),
                                                     bg='white',
                                                     fg='black',
                                                     relief='solid',
                                                     borderwidth=1)
        self.texto_firmar.pack(fill='x')
        
        ttk.Button(doc_frame, text="📁 CARGAR ARCHIVO", 
                  command=self.cargar_archivo_firma,
                  style='Primary.TButton').pack(anchor='w', pady=10)
        
        # Botones de acción
        action_frame = ttk.Frame(tab)
        action_frame.pack(fill='x', pady=15)
        
        ttk.Button(action_frame, text="✍️ FIRMAR DOCUMENTO", 
                  command=self.firmar_texto, 
                  style='Success.TButton').pack(side='left', padx=(0, 20))
        
        ttk.Button(action_frame, text="✅ VERIFICAR FIRMA", 
                  command=self.verificar_firma, 
                  style='Warning.TButton').pack(side='left')
        
        # Firma digital
        firma_frame = ttk.LabelFrame(tab, text="🔏 FIRMA DIGITAL", padding="15")
        firma_frame.pack(fill='x', pady=(0, 15))
        
        self.texto_firma = scrolledtext.ScrolledText(firma_frame, 
                                                    height=6, 
                                                    font=('Consolas', 8),
                                                    bg='#f8f9fa',
                                                    fg='#6c757d',
                                                    relief='solid',
                                                    borderwidth=1)
        self.texto_firma.pack(fill='x')
        
        # Resultado de verificación
        result_frame = ttk.LabelFrame(tab, text="📊 RESULTADO DE VERIFICACIÓN", padding="15")
        result_frame.pack(fill='both', expand=True)
        
        self.resultado_verificacion = scrolledtext.ScrolledText(result_frame, 
                                                               height=6, 
                                                               font=('Arial', 11),
                                                               relief='solid',
                                                               borderwidth=2)
        self.resultado_verificacion.pack(fill='both', expand=True)
        self.resultado_verificacion.insert(1.0, "🔍 El resultado de verificación aparecerá aquí...")
        
        return tab
    
    def actualizar_contador(self, event=None):
        texto = self.texto_original.get(1.0, tk.END)
        count = len(texto) - 1
        color = '#2ecc71' if count > 0 else '#e74c3c'
        self.contador_entrada.config(text=f"📊 Caracteres: {count}", fg=color)
    
    def actualizar_estado_claves(self):
        """Actualiza el estado visual de las claves con colores"""
        if self.gestor_claves.clave_publica:
            self.status_publica.config(text="✅ Cargada", fg=self.colors['secondary'])
        else:
            self.status_publica.config(text="❌ No cargada", fg=self.colors['accent'])
        
        if self.gestor_claves.clave_privada:
            self.status_privada.config(text="✅ Cargada", fg=self.colors['secondary'])
        else:
            self.status_privada.config(text="❌ No cargada", fg=self.colors['accent'])
    
    def actualizar_status(self, mensaje):
        """Actualiza la barra de estado con color"""
        self.status_bar.config(text=mensaje)
    
    # === MÉTODOS DE GESTIÓN DE CLAVES ===
    
    def generar_claves(self):
        self.actualizar_status("🔄 Generando par de claves RSA-2048...")
        exito, mensaje = self.gestor_claves.generar_par_claves()
        if exito:
            self.info_claves.delete(1.0, tk.END)
            info_text = """✅ PAR DE CLAVES GENERADO EXITOSAMENTE

• Algoritmo: RSA
• Tamaño de clave: 2048 bits
• Exponente público: 65537
• Fecha de generación: Claves listas para usar

💡 RECOMENDACIONES DE SEGURIDAD:
• Guarda las claves en ubicaciones seguras
• Nunca compartas tu clave privada
• Usa contraseñas fuertes si encriptas las claves

📁 GUARDA TUS CLAVES USANDO LOS BOTONES ARRIBA"""
            self.info_claves.insert(1.0, info_text)
            self.actualizar_estado_claves()
            messagebox.showinfo("✅ Éxito", "🎉 Par de claves generado correctamente\n\nTus claves están listas para cifrar, descifrar y firmar documentos.")
            self.actualizar_status("🟢 Claves generadas - Listas para usar")
        else:
            messagebox.showerror("❌ Error", f"😞 No se pudieron generar las claves:\n\n{mensaje}")
            self.actualizar_status("🔴 Error al generar claves")
    
    def guardar_clave_publica(self):
        if not self.gestor_claves.clave_publica:
            messagebox.showwarning("⚠️ Advertencia", "No hay clave pública para guardar")
            return
        
        archivo = filedialog.asksaveasfilename(
            defaultextension=".pem",
            filetypes=[("Archivos PEM", "*.pem"), ("Todos los archivos", "*.*")],
            title="💾 Guardar Clave Pública"
        )
        if archivo:
            self.actualizar_status("💾 Guardando clave pública...")
            exito, mensaje = self.gestor_claves.guardar_clave_publica(archivo)
            if exito:
                self.actualizar_status(f"🟢 Clave pública guardada: {archivo}")
            messagebox.showinfo("✅ Éxito" if exito else "❌ Error", mensaje)
    
    def guardar_clave_privada(self):
        if not self.gestor_claves.clave_privada:
            messagebox.showwarning("⚠️ Advertencia", "No hay clave privada para guardar")
            return
        
        archivo = filedialog.asksaveasfilename(
            defaultextension=".pem",
            filetypes=[("Archivos PEM", "*.pem"), ("Todos los archivos", "*.*")],
            title="💾 Guardar Clave Privada"
        )
        if archivo:
            self.actualizar_status("💾 Guardando clave privada...")
            exito, mensaje = self.gestor_claves.guardar_clave_privada(archivo)
            if exito:
                self.actualizar_status(f"🟢 Clave privada guardada: {archivo}")
            messagebox.showinfo("✅ Éxito" if exito else "❌ Error", mensaje)
    
    def cargar_clave_publica(self):
        archivo = filedialog.askopenfilename(
            filetypes=[("Archivos PEM", "*.pem"), ("Todos los archivos", "*.*")],
            title="📂 Seleccionar Clave Pública"
        )
        if archivo:
            self.actualizar_status("📂 Cargando clave pública...")
            exito, mensaje = self.gestor_claves.cargar_clave_publica(archivo)
            if exito:
                self.actualizar_estado_claves()
                self.info_claves.delete(1.0, tk.END)
                self.info_claves.insert(1.0, f"✅ CLAVE PÚBLICA CARGADA\n\nArchivo: {archivo}\n\nLa clave pública está lista para cifrar mensajes y verificar firmas.")
                self.actualizar_status("🟢 Clave pública cargada correctamente")
            messagebox.showinfo("✅ Éxito" if exito else "❌ Error", mensaje)
    
    def cargar_clave_privada(self):
        archivo = filedialog.askopenfilename(
            filetypes=[("Archivos PEM", "*.pem"), ("Todos los archivos", "*.*")],
            title="📂 Seleccionar Clave Privada"
        )
        if archivo:
            self.actualizar_status("📂 Cargando clave privada...")
            exito, mensaje = self.gestor_claves.cargar_clave_privada(archivo)
            if exito:
                self.actualizar_estado_claves()
                self.info_claves.delete(1.0, tk.END)
                self.info_claves.insert(1.0, f"✅ CLAVE PRIVADA CARGADA\n\nArchivo: {archivo}\n\nLa clave privada está lista para descifrar mensajes y firmar documentos.")
                self.actualizar_status("🟢 Clave privada cargada correctamente")
            messagebox.showinfo("✅ Éxito" if exito else "❌ Error", mensaje)
    
    # === MÉTODOS DE CIFRADO ===
    
    def cargar_archivo_cifrado(self):
        archivo = filedialog.askopenfilename(
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")],
            title="📁 Seleccionar archivo para cifrar/descifrar"
        )
        if archivo:
            try:
                with open(archivo, 'r', encoding='utf-8') as f:
                    contenido = f.read()
                self.texto_original.delete(1.0, tk.END)
                self.texto_original.insert(1.0, contenido)
                self.actualizar_contador()
                self.actualizar_status(f"📁 Archivo cargado: {archivo}")
            except Exception as e:
                messagebox.showerror("❌ Error", f"No se pudo cargar el archivo: {str(e)}")
    
    def limpiar_cifrado(self):
        self.texto_original.delete(1.0, tk.END)
        self.texto_cifrado.delete(1.0, tk.END)
        self.texto_descifrado.delete(1.0, tk.END)
        self.actualizar_contador()
        self.actualizar_status("🧹 Campos de cifrado limpiados")
    
    def cifrar_texto(self):
        texto = self.texto_original.get(1.0, tk.END).strip()
        if not texto:
            messagebox.showwarning("⚠️ Advertencia", "Ingrese texto para cifrar")
            return
        
        self.actualizar_status("🔒 Cifrando texto...")
        exito, resultado = self.cifrador.cifrar_texto(texto)
        if exito:
            self.texto_cifrado.delete(1.0, tk.END)
            self.texto_cifrado.insert(1.0, resultado)
            self.actualizar_status("🟢 Texto cifrado correctamente")
            messagebox.showinfo("✅ Éxito", "🔒 Texto cifrado correctamente")
        else:
            messagebox.showerror("❌ Error", resultado)
            self.actualizar_status("🔴 Error al cifrar")
    
    def descifrar_texto(self):
        texto_cifrado = self.texto_cifrado.get(1.0, tk.END).strip()
        if not texto_cifrado:
            messagebox.showwarning("⚠️ Advertencia", "Ingrese texto cifrado para descifrar")
            return
        
        self.actualizar_status("🔓 Descifrando texto...")
        exito, resultado = self.cifrador.descifrar_texto(texto_cifrado)
        if exito:
            self.texto_descifrado.delete(1.0, tk.END)
            self.texto_descifrado.insert(1.0, resultado)
            self.actualizar_status("🟢 Texto descifrado correctamente")
            messagebox.showinfo("✅ Éxito", "🔓 Texto descifrado correctamente")
        else:
            messagebox.showerror("❌ Error", resultado)
            self.actualizar_status("🔴 Error al descifrar")
    
    # === MÉTODOS DE FIRMA DIGITAL ===
    
    def cargar_archivo_firma(self):
        archivo = filedialog.askopenfilename(
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")],
            title="📁 Seleccionar archivo para firmar/verificar"
        )
        if archivo:
            try:
                with open(archivo, 'r', encoding='utf-8') as f:
                    contenido = f.read()
                self.texto_firmar.delete(1.0, tk.END)
                self.texto_firmar.insert(1.0, contenido)
                self.actualizar_status(f"📁 Archivo cargado: {archivo}")
            except Exception as e:
                messagebox.showerror("❌ Error", f"No se pudo cargar el archivo: {str(e)}")
    
    def firmar_texto(self):
        texto = self.texto_firmar.get(1.0, tk.END).strip()
        if not texto:
            messagebox.showwarning("⚠️ Advertencia", "Ingrese texto para firmar")
            return
        
        self.actualizar_status("✍️ Firmando documento...")
        exito, firma = self.firmador.firmar_texto(texto)
        if exito:
            self.texto_firma.delete(1.0, tk.END)
            self.texto_firma.insert(1.0, firma)
            self.actualizar_status("🟢 Documento firmado correctamente")
            messagebox.showinfo("✅ Éxito", "✍️ Documento firmado correctamente")
        else:
            messagebox.showerror("❌ Error", firma)
            self.actualizar_status("🔴 Error al firmar")
    
    def verificar_firma(self):
        texto = self.texto_firmar.get(1.0, tk.END).strip()
        firma = self.texto_firma.get(1.0, tk.END).strip()
        
        if not texto:
            messagebox.showwarning("⚠️ Advertencia", "Ingrese texto para verificar")
            return
        if not firma:
            messagebox.showwarning("⚠️ Advertencia", "Ingrese firma para verificar")
            return
        
        self.actualizar_status("🔍 Verificando firma digital...")
        exito, resultado = self.firmador.verificar_firma(texto, firma)
        
        self.resultado_verificacion.delete(1.0, tk.END)
        self.resultado_verificacion.insert(1.0, resultado)
        
        if exito:
            self.resultado_verificacion.configure(bg='#d4edda', fg='#155724')
            self.actualizar_status("✅ Firma verificada - Documento auténtico")
            messagebox.showinfo("✅ Verificación Exitosa", 
                              "🎉 La firma es VÁLIDA\n\n"
                              "✓ El documento no ha sido modificado\n"
                              "✓ La autenticidad está verificada\n"
                              "✓ El firmante es legítimo")
        else:
            self.resultado_verificacion.configure(bg='#f8d7da', fg='#721c24')
            self.actualizar_status("❌ Firma inválida - Documento alterado")
            messagebox.showerror("❌ Verificación Fallida", 
                               "😞 La firma es INVÁLIDA\n\n"
                               "✗ El documento ha sido modificado\n"
                               "✗ O la firma no corresponde\n"
                               "✗ Posible problema de seguridad")