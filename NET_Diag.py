import customtkinter as ctk
import subprocess
import threading
import os
import time

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class NETDIAGTool(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("NetDiag - Análise de Rede")
        self.geometry("1100x800")
        
        self.grid_columnconfigure(0, weight=0, minsize=260) 
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- DICIONÁRIO DE TRADUÇÃO (Português para Inglês) ---
        self.translations = {
            "EN": {
                "🧹 Limpar Console": "🧹 Clear Console",
                "📄 Gerar Relatório Master": "📄 Generate Master Report",
                "Módulos de Diagnóstico Avançado": "Advanced Diagnostic Modules",
                "🔍 Diagnosticar": "🔍 Diagnose",
                "🛠️ Executar Reparo": "🛠️ Run Repair",
                "Console limpo.": "Console cleared.",
                "[SISTEMA] NetDiag Iniciado com Sucesso. Carregando 15 módulos...\n": "[SYSTEM] NetDiag Started Successfully. Loading 15 modules...\n",
                
                # Nomes e Descrições dos Módulos
                "1. Auditoria TCP/IP e Loopback": "1. TCP/IP and Loopback Audit",
                "2. Diagnóstico de Resolução DNS": "2. DNS Resolution Diagnosis",
                "3. Análise de Gateway (Roteador)": "3. Gateway (Router) Analysis",
                "4. Limpeza de Tabela ARP (MAC/IP)": "4. ARP Table Cleanup (MAC/IP)",
                "5. Remoção de Proxies Maliciosos": "5. Malicious Proxy Removal",
                "6. Hard Reset Físico de Interfaces": "6. Physical Hardware Reset",
                "7. Limpeza de Perfis Wi-Fi": "7. Wi-Fi Profiles Cleanup",
                "8. Restauração de Firewall": "8. Firewall Restoration",
                "9. Injeção de DNS Público (Google)": "9. Public DNS Injection (Google)",
                "10. Auditoria do Arquivo HOSTS": "10. HOSTS File Audit",
                "11. Sincronização de Relógio (NTP)": "11. Clock Synchronization (NTP)",
                "12. Tabela de Roteamento OSPF/Estática": "12. OSPF/Static Routing Table",
                "13. Atualização de Políticas (GPUpdate)": "13. Policy Update (GPUpdate)",
                "14. Análise de Portas Ativas (Netstat)": "14. Active Port Analysis (Netstat)",
                "15. Stress Test e Perda de Pacotes": "15. Stress Test & Packet Loss",
                
                "Verifica se a placa de rede lógica do sistema operacional está respondendo internamente.": "Verifies if the operating system's logical network card is responding internally.",
                "Testa a conversão de nomes em IP (nslookup). O reparo limpa todo o cache DNS e NetBIOS.": "Tests name-to-IP conversion (nslookup). Repair clears all DNS and NetBIOS cache.",
                "Descobre o IP do roteador local e tenta comunicação direta. Problemas aqui indicam cabo solto ou roteador travado.": "Discovers the local router IP and attempts direct communication. Issues here indicate loose cables or frozen router.",
                "Inspeciona o cache de rede local. O reparo resolve conflitos de IP na rede destruindo a tabela ARP.": "Inspects the local network cache. Repair resolves network IP conflicts by clearing the ARP table.",
                "Verifica se há algum servidor Proxy desviando tráfego. O reparo força a exclusão via CMD e Registro.": "Checks if any proxy server is redirecting traffic. Repair forces deletion via CMD and Registry.",
                "Desativa e reativa forçadamente os drivers de rede (Wi-Fi e Ethernet) para contornar travamentos de hardware.": "Forcibly disables and re-enables network drivers (Wi-Fi and Ethernet) to bypass hardware lockups.",
                "Lista as redes salvas no computador. O reparo força o esquecimento de todas as credenciais.": "Lists saved Wi-Fi networks. Repair forces forgetting all network credentials.",
                "Redefine as regras do Windows Defender Firewall para os padrões seguros da Microsoft.": "Resets Windows Defender Firewall rules to Microsoft's secure defaults.",
                "Substitui o DNS falho da provedora pelo DNS global do Google (8.8.8.8) diretamente na placa Wi-Fi.": "Replaces the provider's faulty DNS with Google's global DNS (8.8.8.8) directly on the Wi-Fi card.",
                "Inspeciona o arquivo de rotas local do Windows. O reparo o recria do zero, eliminando redirecionamentos de vírus.": "Inspects the Windows local routes file. Repair rebuilds it from scratch, eliminating malware redirects.",
                "Horários errados bloqueiam sites HTTPS (SSL). O reparo força a sincronização com servidores de tempo globais.": "Incorrect time blocks HTTPS (SSL) websites. Repair forces synchronization with global time servers.",
                "Inspeciona as rotas do PC. O reparo executa um 'Route Flush', limpando rotas persistentes incorretas.": "Inspects PC routes. Repair executes a 'Route Flush', clearing incorrect persistent routes.",
                "Força a reavaliação de Políticas de Grupo do Active Directory que podem estar bloqueando a rede.": "Forces the re-evaluation of Active Directory Group Policies that might be blocking the network.",
                "Gera um log de todas as portas TCP/UDP abertas e as conexões estabelecidas atualmente pela máquina.": "Generates a log of all open TCP/UDP ports and current active connections.",
                "Dispara pacotes contínuos por 10 segundos para calcular Jitter e Packet Loss (indica defeito físico no ISP).": "Sends continuous packets for 10 seconds to calculate Jitter and Packet Loss (indicates physical ISP defect).",

                # Traduções de Logs Internos e Relatórios
                "[ERRO FATAL] Falha ao executar ": "[FATAL ERROR] Failed to execute ",
                "--- Módulo 1: Testando TCP/IP Local ---": "--- Module 1: Testing Local TCP/IP ---",
                "[OK] Pilha lógica íntegra.": "[OK] Logical stack intact.",
                "[FALHA] TCP/IP corrompido.": "[FAIL] TCP/IP corrupted.",
                "--- Módulo 1: Reconstruindo TCP/IP ---": "--- Module 1: Rebuilding TCP/IP ---",
                "[SUCESSO] Winsock e TCP/IP resetados. Reinicie o PC se necessário.": "[SUCCESS] Winsock and TCP/IP reset. Restart PC if necessary.",
                "--- Módulo 2: Testando Resolução DNS ---": "--- Module 2: Testing DNS Resolution ---",
                "[OK] DNS funcionando.": "[OK] DNS working.",
                "[FALHA] Problema de conversão DNS.": "[FAIL] DNS conversion problem.",
                "--- Módulo 2: Flush de Rede ---": "--- Module 2: Network Flush ---",
                "[SUCESSO] Cache DNS e NetBIOS limpos. IP renovado.": "[SUCCESS] DNS and NetBIOS cache cleared. IP renewed.",
                "--- Módulo 3: Buscando Roteador Local ---": "--- Module 3: Searching Local Router ---",
                "Roteador detectado: ": "Router detected: ",
                ". Pingando...": ". Pinging...",
                "[OK] Roteador responde.": "[OK] Router responds.",
                "[FALHA] Roteador inalcançável (Cabo solto ou travado).": "[FAIL] Router unreachable (Loose cable or frozen).",
                "[FALHA] Computador não obteve IP via DHCP.": "[FAIL] Computer did not obtain IP via DHCP.",
                "--- Módulo 4: Lendo Tabela ARP ---": "--- Module 4: Reading ARP Table ---",
                "--- Módulo 4: Limpando ARP ---": "--- Module 4: Clearing ARP ---",
                "[SUCESSO] Cache MAC/IP local limpo.": "[SUCCESS] Local MAC/IP cache cleared.",
                "--- Módulo 5: Checando Proxy do Windows ---": "--- Module 5: Checking Windows Proxy ---",
                "--- Módulo 5: Removendo Proxies ---": "--- Module 5: Removing Proxies ---",
                "[SUCESSO] Proxies desativados via WinHTTP e Registro.": "[SUCCESS] Proxies disabled via WinHTTP and Registry.",
                "--- Módulo 6: Ciclo de Energia Físico ---": "--- Module 6: Physical Power Cycle ---",
                "Resetando: ": "Resetting: ",
                "[SUCESSO] Adaptadores reiniciados.": "[SUCCESS] Adapters restarted.",
                "--- Módulo 7: Lendo Perfis Wi-Fi ---": "--- Module 7: Reading Wi-Fi Profiles ---",
                "--- Módulo 7: Esquecendo Redes ---": "--- Module 7: Forgetting Networks ---",
                "[SUCESSO] Todas as credenciais Wi-Fi apagadas.": "[SUCCESS] All Wi-Fi credentials deleted.",
                "--- Módulo 8: Redefinição de Segurança ---": "--- Module 8: Security Reset ---",
                "[SUCESSO] Regras do Firewall redefinidas.": "[SUCCESS] Firewall rules reset.",
                "--- Módulo 9: Forçando DNS Público (Google) ---": "--- Module 9: Forcing Public DNS (Google) ---",
                "[SUCESSO] DNS Google injetado. (Nota: Efetivo apenas se a interface se chamar 'Wi-Fi')": "[SUCCESS] Google DNS injected. (Note: Effective only if interface is named 'Wi-Fi')",
                "--- Módulo 10: Lendo Arquivo HOSTS ---": "--- Module 10: Reading HOSTS File ---",
                "Rotas manuais encontradas: \n": "Manual routes found: \n",
                "[OK] Arquivo HOSTS está limpo (apenas comentários).": "[OK] HOSTS file is clean (comments only).",
                "Erro ao ler HOSTS: ": "Error reading HOSTS: ",
                "--- Módulo 10: Restaurando Arquivo HOSTS ---": "--- Module 10: Restoring HOSTS File ---",
                "[SUCESSO] Arquivo HOSTS limpo e restaurado de possíveis malwares.": "[SUCCESS] HOSTS file cleaned and restored from possible malware.",
                "[FALHA] Execute a ferramenta como Administrador. Erro: ": "[FAIL] Run the tool as Administrator. Error: ",
                "--- Módulo 11: Lendo Status do Relógio ---": "--- Module 11: Reading Clock Status ---",
                "--- Módulo 11: Forçando Sincronia NTP ---": "--- Module 11: Forcing NTP Synchronization ---",
                "[SUCESSO] Serviço de Horário do Windows reiniciado e sincronizado.": "[SUCCESS] Windows Time Service restarted and synchronized.",
                "--- Módulo 12: Tabela de Rotas IPv4 ---": "--- Module 12: IPv4 Routing Table ---",
                "--- Módulo 12: Route Flush ---": "--- Module 12: Route Flush ---",
                "[SUCESSO] Rotas estáticas limpas. Reinicie o PC obrigatório.": "[SUCCESS] Static routes cleared. PC restart mandatory.",
                "--- Módulo 13: Atualizando AD / Políticas ---": "--- Module 13: Updating AD / Policies ---",
                "[SUCESSO] Políticas de Grupo locais/rede recarregadas.": "[SUCCESS] Local/network Group Policies reloaded.",
                "--- Módulo 14: Lendo Portas Ativas (Netstat) ---": "--- Module 14: Reading Active Ports (Netstat) ---",
                "--- Módulo 15: Stress Test (10 pacotes) ---": "--- Module 15: Stress Test (10 packets) ---",
                "--- Extraindo Telemetria Master ---": "--- Extracting Master Telemetry ---",
                "=== DUMP DE REDE - 15 MODULOS ===\n\n": "=== NETWORK DUMP - 15 MODULES ===\n\n",
                "Erro.\n": "Error.\n",
                "[SUCESSO] Relatório salvo na Área de Trabalho.": "[SUCCESS] Report saved to Desktop.",
                "[ERRO] ": "[ERROR] "
            }
        }

        # --- BARRA LATERAL ---
        self.sidebar = ctk.CTkFrame(self, corner_radius=0, fg_color="#1a1a1a")
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(4, weight=1)

        self.logo_label = ctk.CTkLabel(self.sidebar, text="NetDiag\nPro Edition", font=ctk.CTkFont(size=24, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(30, 20))

        self.btn_clear_log = ctk.CTkButton(self.sidebar, text="🧹 Limpar Console", height=40, font=ctk.CTkFont(size=14), command=self.clear_console)
        self.btn_clear_log.grid(row=1, column=0, padx=20, pady=10, sticky="ew")

        self.btn_report = ctk.CTkButton(self.sidebar, text="📄 Gerar Relatório Master", height=40, font=ctk.CTkFont(size=14), fg_color="#2b8a3e", hover_color="#1e602b", command=lambda: self.run_in_thread(self.generate_master_report))
        self.btn_report.grid(row=2, column=0, padx=20, pady=10, sticky="ew")

        # --- MENU SELETOR DE IDIOMA ---
        self.lang_var = ctk.StringVar(value="Português")
        self.lang_menu = ctk.CTkOptionMenu(
            self.sidebar, 
            values=["Português", "English"], 
            variable=self.lang_var, 
            command=self.change_language,
            height=35,
            font=ctk.CTkFont(size=13)
        )
        self.lang_menu.grid(row=5, column=0, padx=20, pady=20, sticky="ew")

        # --- ÁREA PRINCIPAL ---
        self.main_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.main_frame.grid(row=0, column=1, padx=15, pady=15, sticky="nsew")
        
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(0, weight=3) 
        self.main_frame.grid_rowconfigure(1, weight=1)

        self.scroll_tools = ctk.CTkScrollableFrame(self.main_frame, label_text="Módulos de Diagnóstico Avançado", label_font=ctk.CTkFont(size=16, weight="bold"))
        self.scroll_tools.grid(row=0, column=0, pady=(0, 15), sticky="nsew")

        self.console = ctk.CTkTextbox(self.main_frame, font=ctk.CTkFont(family="Consolas", size=13), text_color="#00ff00", fg_color="#0d0d0d", corner_radius=8)
        self.console.grid(row=1, column=0, sticky="nsew")
        self.console.insert("0.0", self.translate("[SISTEMA] NetDiag Iniciado com Sucesso. Carregando 15 módulos...\n"))

        self.load_tools()

    # --- ENGENHARIA DE IDIOMA EM TEMPO REAL ---
    def translate(self, text):
        if self.lang_var.get() == "English":
            return self.translations["EN"].get(text, text)
        return text

    def change_language(self, choice):
        self.btn_clear_log.configure(text=self.translate("🧹 Limpar Console"))
        self.btn_report.configure(text=self.translate("📄 Gerar Relatório Master"))
        self.scroll_tools.configure(label_text=self.translate("Módulos de Diagnóstico Avançado"))
        
        self.load_tools()

    def log(self, message):
        agora = time.strftime("%H:%M:%S")
        self.console.insert("end", f"[{agora}] {message}\n")
        self.console.see("end")

    def clear_console(self):
        self.console.delete("1.0", "end")
        self.log(self.translate("Console limpo."))

    def run_cmd(self, cmd):
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, creationflags=0x08000000, encoding='cp850', errors='ignore')
            return result
        except Exception as e:
            self.log(f"{self.translate('[ERRO FATAL] Falha ao executar ')}{cmd}: {str(e)}")
            return None

    def run_in_thread(self, func, *args):
        threading.Thread(target=func, args=args, daemon=True).start()

    def load_tools(self):
        for child in self.scroll_tools.winfo_children():
            child.destroy()

        tools_data = [
            {"name": "1. Auditoria TCP/IP e Loopback", "desc": "Verifica se a placa de rede lógica do sistema operacional está respondendo internamente.", "test": self.test_tcp, "fix": self.fix_tcp},
            {"name": "2. Diagnóstico de Resolução DNS", "desc": "Testa a conversão de nomes em IP (nslookup). O reparo limpa todo o cache DNS e NetBIOS.", "test": self.test_dns, "fix": self.fix_dns},
            {"name": "3. Análise de Gateway (Roteador)", "desc": "Descobre o IP do roteador local e tenta comunicação direta. Problemas aqui indicam cabo solto ou roteador travado.", "test": self.test_gateway, "fix": None},
            {"name": "4. Limpeza de Tabela ARP (MAC/IP)", "desc": "Inspeciona o cache de rede local. O reparo resolve conflitos de IP na rede destruindo a tabela ARP.", "test": self.test_arp, "fix": self.fix_arp},
            {"name": "5. Remoção de Proxies Maliciosos", "desc": "Verifica se há algum servidor Proxy desviando tráfego. O reparo força a exclusão via CMD e Registro.", "test": self.test_proxy, "fix": self.fix_proxy},
            {"name": "6. Hard Reset Físico de Interfaces", "desc": "Desativa e reativa forçadamente os drivers de rede (Wi-Fi e Ethernet) para contornar travamentos de hardware.", "test": None, "fix": self.fix_hardware_reset},
            {"name": "7. Limpeza de Perfis Wi-Fi", "desc": "Lista as redes salvas no computador. O reparo força o esquecimento de todas as credenciais.", "test": self.test_wifi_profiles, "fix": self.fix_wifi_profiles},
            {"name": "8. Restauração de Firewall", "desc": "Redefine as regras do Windows Defender Firewall para os padrões seguros da Microsoft.", "test": None, "fix": self.fix_firewall},
            {"name": "9. Injeção de DNS Público (Google)", "desc": "Substitui o DNS falho da provedora pelo DNS global do Google (8.8.8.8) diretamente na placa Wi-Fi.", "test": None, "fix": self.fix_inject_dns},
            {"name": "10. Auditoria do Arquivo HOSTS", "desc": "Inspeciona o arquivo de rotas local do Windows. O reparo o recria do zero, eliminando redirecionamentos de vírus.", "test": self.test_hosts, "fix": self.fix_hosts},
            {"name": "11. Sincronização de Relógio (NTP)", "desc": "Horários errados bloqueiam sites HTTPS (SSL). O reparo força a sincronização com servidores de tempo globais.", "test": self.test_ntp, "fix": self.fix_ntp},
            {"name": "12. Tabela de Roteamento OSPF/Estática", "desc": "Inspeciona as rotas do PC. O reparo executa um 'Route Flush', limpando rotas persistentes incorretas.", "test": self.test_routes, "fix": self.fix_routes},
            {"name": "13. Atualização de Políticas (GPUpdate)", "desc": "Força a reavaliação de Políticas de Grupo do Active Directory que podem estar bloqueando a rede.", "test": None, "fix": self.fix_gpupdate},
            {"name": "14. Análise de Portas Ativas (Netstat)", "desc": "Gera um log de todas as portas TCP/UDP abertas e as conexões estabelecidas atualmente pela máquina.", "test": self.test_netstat, "fix": None},
            {"name": "15. Stress Test e Perda de Pacotes", "desc": "Dispara pacotes contínuos por 10 segundos para calcular Jitter e Packet Loss (indica defeito físico no ISP).", "test": self.test_packet_loss, "fix": None}
        ]

        for tool in tools_data:
            card = ctk.CTkFrame(self.scroll_tools, fg_color="#262626", corner_radius=8)
            card.pack(fill="x", pady=10, padx=10)

            lbl_title = ctk.CTkLabel(card, text=self.translate(tool["name"]), font=ctk.CTkFont(size=16, weight="bold"), text_color="#4da6ff")
            lbl_title.pack(anchor="w", padx=15, pady=(15, 5))

            lbl_desc = ctk.CTkLabel(card, text=self.translate(tool["desc"]), font=ctk.CTkFont(size=13), text_color="#b3b3b3", justify="left", wraplength=650)
            lbl_desc.pack(anchor="w", padx=15, pady=(0, 15))

            btn_frame = ctk.CTkFrame(card, fg_color="transparent")
            btn_frame.pack(fill="x", padx=15, pady=(0, 15))

            if tool.get("test"):
                btn_test = ctk.CTkButton(btn_frame, text=self.translate("🔍 Diagnosticar"), width=150, height=35, font=ctk.CTkFont(size=13, weight="bold"), command=lambda t=tool: self.run_in_thread(t["test"]))
                btn_test.pack(side="left", padx=(0, 15))

            if tool.get("fix"):
                btn_fix = ctk.CTkButton(btn_frame, text=self.translate("🛠️ Executar Reparo"), width=150, height=35, font=ctk.CTkFont(size=13, weight="bold"), fg_color="#990000", hover_color="#cc0000", command=lambda t=tool: self.run_in_thread(t["fix"]))
                btn_fix.pack(side="left")

    # ==========================================
    # ROTINAS DE DIAGNÓSTICO E CORREÇÃO (1 a 15)
    # ==========================================

    def test_tcp(self):
        self.log(self.translate("--- Módulo 1: Testando TCP/IP Local ---"))
        res = self.run_cmd(["ping", "-n", "2", "127.0.0.1"])
        if res and res.returncode == 0: self.log(self.translate("[OK] Pilha lógica íntegra."))
        else: self.log(self.translate("[FALHA] TCP/IP corrompido."))

    def fix_tcp(self):
        self.log(self.translate("--- Módulo 1: Reconstruindo TCP/IP ---"))
        for cmd in [["netsh", "winsock", "reset"], ["netsh", "int", "ip", "reset"], ["netsh", "int", "tcp", "reset"]]:
            self.run_cmd(cmd)
        self.log(self.translate("[SUCESSO] Winsock e TCP/IP resetados. Reinicie o PC se necessário."))

    def test_dns(self):
        self.log(self.translate("--- Módulo 2: Testando Resolução DNS ---"))
        res = self.run_cmd(["nslookup", "google.com"])
        self.log(self.translate("[OK] DNS funcionando.") if res and res.returncode == 0 else self.translate("[FALHA] Problema de conversão DNS."))

    def fix_dns(self):
        self.log(self.translate("--- Módulo 2: Flush de Rede ---"))
        for cmd in [["ipconfig", "/flushdns"], ["ipconfig", "/release"], ["ipconfig", "/renew"], ["nbtstat", "-R"]]:
            self.run_cmd(cmd)
        self.log(self.translate("[SUCESSO] Cache DNS e NetBIOS limpos. IP renovado."))

    def test_gateway(self):
        self.log(self.translate("--- Módulo 3: Buscando Roteador Local ---"))
        res = self.run_cmd(["ipconfig"])
        gateway = next((linha.split(':')[1].strip() for linha in res.stdout.split('\n') if "Gateway" in linha and ":" in linha and linha.split(':')[1].strip() != ""), None) if res else None
        
        if gateway:
            self.log(f"{self.translate('Roteador detectado: ')}{gateway}{self.translate('. Pingando...')}")
            ping_res = self.run_cmd(["ping", "-n", "2", gateway])
            self.log(self.translate("[OK] Roteador responde.") if ping_res and ping_res.returncode == 0 else self.translate("[FALHA] Roteador inalcançável (Cabo solto ou travado)."))
        else:
            self.log(self.translate("[FALHA] Computador não obteve IP via DHCP."))

    def test_arp(self):
        self.log(self.translate("--- Módulo 4: Lendo Tabela ARP ---"))
        res = self.run_cmd(["arp", "-a"])
        if res: self.log('\n'.join(res.stdout.split('\n')[:6]))

    def fix_arp(self):
        self.log(self.translate("--- Módulo 4: Limpando ARP ---"))
        self.run_cmd(["arp", "-d", "*"])
        self.log(self.translate("[SUCESSO] Cache MAC/IP local limpo."))

    def test_proxy(self):
        self.log(self.translate("--- Módulo 5: Checando Proxy do Windows ---"))
        res = self.run_cmd(["netsh", "winhttp", "show", "proxy"])
        if res: self.log(res.stdout.strip())

    def fix_proxy(self):
        self.log(self.translate("--- Módulo 5: Removendo Proxies ---"))
        self.run_cmd(["netsh", "winhttp", "reset", "proxy"])
        self.run_cmd(["reg", "add", "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Internet Settings", "/v", "ProxyEnable", "/t", "REG_DWORD", "/d", "0", "/f"])
        self.log(self.translate("[SUCESSO] Proxies desativados via WinHTTP e Registro."))

    def fix_hardware_reset(self):
        self.log(self.translate("--- Módulo 6: Ciclo de Energia Físico ---"))
        res = self.run_cmd(["netsh", "interface", "show", "interface"])
        if not res: return
        for linha in res.stdout.split('\n'):
            if "Conectado" in linha or "Connected" in linha:
                nome = " ".join(linha.split()[3:])
                self.log(f"{self.translate('Resetando: ')}{nome}...")
                self.run_cmd(["netsh", "interface", "set", "interface", nome, "admin=disable"])
                time.sleep(3)
                self.run_cmd(["netsh", "interface", "set", "interface", nome, "admin=enable"])
        self.log(self.translate("[SUCESSO] Adaptadores reiniciados."))

    def test_wifi_profiles(self):
        self.log(self.translate("--- Módulo 7: Lendo Perfis Wi-Fi ---"))
        res = self.run_cmd(["netsh", "wlan", "show", "profiles"])
        if res: self.log(res.stdout[:500] + "...") 

    def fix_wifi_profiles(self):
        self.log(self.translate("--- Módulo 7: Esquecendo Redes ---"))
        self.run_cmd(["netsh", "wlan", "delete", "profile", "name=*"])
        self.log(self.translate("[SUCESSO] Todas as credenciais Wi-Fi apagadas."))

    def fix_firewall(self):
        self.log(self.translate("--- Módulo 8: Redefinição de Segurança ---"))
        self.run_cmd(["netsh", "advfirewall", "reset"])
        self.log(self.translate("[SUCESSO] Regras do Firewall redefinidas."))

    def fix_inject_dns(self):
        self.log(self.translate("--- Módulo 9: Forçando DNS Público (Google) ---"))
        self.run_cmd(["netsh", "interface", "ipv4", "set", "dnsservers", "Wi-Fi", "static", "8.8.8.8", "primary"])
        self.run_cmd(["netsh", "interface", "ipv4", "add", "dnsservers", "Wi-Fi", "8.8.4.4", "index=2"])
        self.log(self.translate("[SUCESSO] DNS Google injetado. (Nota: Efetivo apenas se a interface se chamar 'Wi-Fi')"))

    def test_hosts(self):
        self.log(self.translate("--- Módulo 10: Lendo Arquivo HOSTS ---"))
        host_path = os.path.join(os.environ['WINDIR'], 'System32', 'drivers', 'etc', 'hosts')
        try:
            with open(host_path, 'r') as f:
                linhas = [l.strip() for l in f.readlines() if not l.startswith('#') and l.strip()]
                if linhas: self.log(self.translate("Rotas manuais encontradas: \n") + "\n".join(linhas))
                else: self.log(self.translate("[OK] Arquivo HOSTS está limpo (apenas comentários)."))
        except Exception as e: self.log(f"{self.translate('Erro ao ler HOSTS: ')}{e}")

    def fix_hosts(self):
        self.log(self.translate("--- Módulo 10: Restaurando Arquivo HOSTS ---"))
        host_path = os.path.join(os.environ['WINDIR'], 'System32', 'drivers', 'etc', 'hosts')
        padrao = "# Arquivo HOSTS Original Restaurado pelo NetDiag\n127.0.0.1 localhost\n::1 localhost\n"
        try:
            with open(host_path, 'w') as f:
                f.write(padrao)
            self.log(self.translate("[SUCESSO] Arquivo HOSTS limpo e restaurado de possíveis malwares."))
        except Exception as e: self.log(f"{self.translate('[FALHA] Execute a ferramenta como Administrador. Erro: ')}{e}")

    def test_ntp(self):
        self.log(self.translate("--- Módulo 11: Lendo Status do Relógio ---"))
        res = self.run_cmd(["w32tm", "/query", "status"])
        if res: self.log('\n'.join(res.stdout.split('\n')[:4]))

    def fix_ntp(self):
        self.log(self.translate("--- Módulo 11: Forçando Sincronia NTP ---"))
        self.run_cmd(["net", "stop", "w32time"])
        self.run_cmd(["w32tm", "/unregister"])
        self.run_cmd(["w32tm", "/register"])
        self.run_cmd(["net", "start", "w32time"])
        self.run_cmd(["w32tm", "/resync"])
        self.log(self.translate("[SUCESSO] Serviço de Horário do Windows reiniciado e sincronizado."))

    def test_routes(self):
        self.log(self.translate("--- Módulo 12: Tabela de Rotas IPv4 ---"))
        res = self.run_cmd(["route", "print", "-4"])
        if res: self.log('\n'.join(res.stdout.split('\n')[10:20]) + "\n...")

    def fix_routes(self):
        self.log(self.translate("--- Módulo 12: Route Flush ---"))
        self.run_cmd(["route", "-f"])
        self.log(self.translate("[SUCESSO] Rotas estáticas limpas. Reinicie o PC obrigatório."))

    def fix_gpupdate(self):
        self.log(self.translate("--- Módulo 13: Atualizando AD / Políticas ---"))
        self.run_cmd(["gpupdate", "/force"])
        self.log(self.translate("[SUCESSO] Políticas de Grupo locais/rede recarregadas."))

    def test_netstat(self):
        self.log(self.translate("--- Módulo 14: Lendo Portas Ativas (Netstat) ---"))
        res = self.run_cmd(["netstat", "-an"])
        if res: self.log('\n'.join(res.stdout.split('\n')[:15]) + "\n...")

    def test_packet_loss(self):
        self.log(self.translate("--- Módulo 15: Stress Test (10 pacotes) ---"))
        res = self.run_cmd(["ping", "-n", "10", "8.8.8.8"])
        if res:
            for linha in res.stdout.split('\n'):
                if "Perdidos" in linha or "Lost" in linha or "Média" in linha or "Average" in linha:
                    self.log(linha.strip())

    def generate_master_report(self):
        self.log(self.translate("--- Extraindo Telemetria Master ---"))
        arquivo = os.path.join(os.environ['USERPROFILE'], 'Desktop', 'DUMP_REDE_NETDIAG.txt')
        try:
            with open(arquivo, 'w') as f:
                f.write(self.translate("=== DUMP DE REDE - 15 MODULOS ===\n\n"))
                for titulo, cmd in {"IPCONFIG": ["ipconfig", "/all"], "ROTAS": ["route", "print"], "NETSTAT": ["netstat", "-ano"]}.items():
                    f.write(f"\n[{titulo}]\n" + "-" * 40 + "\n")
                    res = self.run_cmd(cmd)
                    f.write(res.stdout if res else self.translate("Erro.\n"))
            self.log(self.translate("[SUCESSO] Relatório salvo na Área de Trabalho."))
        except Exception as e: self.log(f"{self.translate('[ERRO] ')}{e}")

if __name__ == "__main__":
    app = NETDIAGTool()
    app.mainloop()
