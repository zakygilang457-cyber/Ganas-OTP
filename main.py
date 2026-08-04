#!/usr/bin/env python3
# main.py Ganas -OTP OTP SPAMMER

import sys
import os
import time
import random
import threading
import json
import re
from datetime import datetime
from colorama import Fore, Style, init

from main_engine import run_single_round, run_infinite_loop, run_turbo_mode

init(autoreset=True)
VERSION = "3.0.0"

exec_data = {
    'target': '',
    'threads': 90,
    'total_api': 120,
    'status': 'Initializing...',
    'progress': 0,
    'sent': 0,
    'success': 0,
    'failed': 0,
    'last_log': 'Starting...',
    'start_time': None
}

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def banner():
    print(f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║                                                                          ║
║  {Fore.GREEN} ██████╗ ██╗██╗     ███████╗███████╗{Fore.CYAN}              ║
║  {Fore.GREEN}██╔════╝ ██║██║     ╚══███╔╝╚══███╔╝{Fore.CYAN}              ║
║  {Fore.GREEN}██║  ███╗██║██║       ███╔╝   ███╔╝ {Fore.CYAN}              ║
║  {Fore.GREEN}██║   ██║██║██║      ███╔╝   ███╔╝  {Fore.CYAN}              ║
║  {Fore.GREEN}╚██████╔╝██║███████╗███████╗███████╗{Fore.CYAN}              ║
║  {Fore.GREEN} ╚═════╝ ╚═╝╚══════╝╚══════╝╚══════╝{Fore.CYAN}              ║
║                                                                          ║
║  {Fore.YELLOW}╔══════════════════════════════════════════════════════════════╗{Fore.CYAN}║
║  {Fore.YELLOW}║  {Fore.WHITE}🔥 OTP SPAMMER PREMIUM {Fore.YELLOW}│ {Fore.GREEN}APIs: 39 {Fore.YELLOW}│ {Fore.CYAN}Ver: {VERSION}  {Fore.YELLOW}║{Fore.CYAN}║
║  {Fore.YELLOW}║  {Fore.WHITE}👤 Author: GILZZ {Fore.YELLOW}│ {Fore.WHITE}📱 TikTok: @gilzz_    {Fore.YELLOW}║{Fore.CYAN}║
║  {Fore.YELLOW}╚══════════════════════════════════════════════════════════════╝{Fore.CYAN}║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
""")

def menu():
    print(f"""
{Fore.CYAN}┌──────────────────────────────────────────────────────────────┐
│  {Fore.WHITE}📋 MENU UTAMA {Fore.CYAN}│ {Fore.GREEN}GILZZ - OTP Spammer{Fore.CYAN}                         │
├──────────────────────────────────────────────────────────────┤
│  {Fore.GREEN}[1]{Fore.WHITE} Single Round  {Fore.CYAN}- Kirim sekali ke semua API{Fore.WHITE}       │
│  {Fore.GREEN}[2]{Fore.WHITE} Infinite Loop {Fore.CYAN}- Kirim berulang dengan jeda{Fore.WHITE}      │
│  {Fore.GREEN}[3]{Fore.WHITE} Turbo Mode    {Fore.CYAN}- Multi-thread super cepat{Fore.WHITE}        │
│  {Fore.GREEN}[4]{Fore.WHITE} Target List   {Fore.CYAN}- Lihat daftar target API{Fore.WHITE}         │
│  {Fore.GREEN}[5]{Fore.WHITE} Keluar        {Fore.CYAN}- Tutup aplikasi{Fore.WHITE}                  │
├──────────────────────────────────────────────────────────────┤
│  {Fore.YELLOW}💡 Created by GILZZ - Gunakan dengan bijak{Fore.WHITE}            │
└──────────────────────────────────────────────────────────────┘{Style.RESET_ALL}
""")

def show_targets():
    clear()
    print(f"{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗")
    print(f"║  {Fore.WHITE}📱 DAFTAR TARGET API {Fore.CYAN}│ {Fore.GREEN}GILZZ - OTP Spammer{Fore.CYAN}    ║")
    print(f"╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
    
    try:
        from targets import TARGETS
        for i, t in enumerate(TARGETS, 1):
            name = t.get('name', 'Unknown')
            post_type = t.get('post_type', 'unknown')
            status = f"{Fore.GREEN}✓{Style.RESET_ALL}" if t.get('success_on') else f"{Fore.YELLOW}?{Style.RESET_ALL}"
            print(f"  {Fore.CYAN}{i:>2}.{Style.RESET_ALL} {Fore.WHITE}{name:<20}{Style.RESET_ALL} {Fore.GREEN}{post_type:<15}{Style.RESET_ALL} {status}")
    except:
        print(f"{Fore.RED}✗ targets.py tidak ditemukan!{Style.RESET_ALL}")
    
    print(f"\n{Fore.YELLOW}Total: {len(TARGETS)} API{Style.RESET_ALL}")
    input(f"\n{Fore.CYAN}Tekan Enter untuk kembali...{Style.RESET_ALL}")

def show_progress(data):
    clear()
    print(f"{Fore.CYAN}╔{'═'*58}╗")
    print(f"║  {Fore.WHITE}⚡ GILZZ - OTP SPAMMER{Fore.CYAN}{' ' * 33}║")
    print(f"╠{'═'*58}╣")
    print(f"║  Target   : {Fore.YELLOW}{data.get('target', 'N/A'):<42}{Fore.CYAN}║")
    print(f"║  Threads  : {Fore.YELLOW}{data.get('threads', 5):<42}{Fore.CYAN}║")
    print(f"║  APIs     : {Fore.YELLOW}{data.get('total_api', 39):<42}{Fore.CYAN}║")
    print(f"║  Status   : {Fore.GREEN}{data.get('status', 'Running...'):<42}{Fore.CYAN}║")
    
    prog = data.get('progress', 0)
    bar = '█' * int(40 * prog / 100) + '░' * (40 - int(40 * prog / 100))
    print(f"║  Progress : {Fore.CYAN}[{Fore.GREEN}{bar}{Fore.CYAN}] {prog}%{Fore.CYAN}{' ' * (58 - 12 - len(f'[{bar}] {prog}%'))}║")
    print(f"╠{'═'*58}╣")
    
    sent = data.get('sent', 0)
    success = data.get('success', 0)
    failed = data.get('failed', 0)
    rate = (success / (sent + 1)) * 100 if sent > 0 else 0
    print(f"║  Sent: {Fore.YELLOW}{sent:>4}{Fore.CYAN}  Success: {Fore.GREEN}{success:>4}{Fore.CYAN}  Failed: {Fore.RED}{failed:>4}{Fore.CYAN}  Rate: {Fore.YELLOW}{rate:>5.1f}%{Fore.CYAN}  ║")
    
    if data.get('start_time'):
        elapsed = int(time.time() - data['start_time'])
        print(f"║  Elapsed: {Fore.WHITE}{elapsed//60:02d}:{elapsed%60:02d}{Fore.CYAN}{' ' * (58 - 12 - len(f'{elapsed//60:02d}:{elapsed%60:02d}'))}║")
    
    log = data.get('last_log', '')[:40]
    if log:
        color = Fore.GREEN if 'success' in log.lower() else Fore.RED if any(x in log.lower() for x in ['fail','error','timeout']) else Fore.WHITE
        print(f"║  Log    : {color}{log:<40}{Fore.CYAN}║")
    
    print(f"║  {Fore.GREEN}👤 GILZZ - OTP Spammer{Fore.CYAN}{' ' * 35}║")
    print(f"╚{'═'*58}╝{Style.RESET_ALL}")

def get_target():
    print(f"\n{Fore.CYAN}┌{'─'*50}┐")
    print(f"│  {Fore.WHITE}📱 Masukkan nomor target (08xx atau 62xx){Fore.CYAN}│")
    print(f"└{'─'*50}┘{Style.RESET_ALL}")
    return input(f"\n{Fore.GREEN}➜ {Style.RESET_ALL}").strip()

def main():
    clear()
    banner()
    menu()
    
    try:
        choice = input(f"\n{Fore.YELLOW}Pilih menu (1-5): {Style.RESET_ALL}").strip()
        
        if choice == "5":
            print(f"\n{Fore.GREEN}✓ Sampai jumpa!{Style.RESET_ALL}")
            print(f"{Fore.GREEN}👤 GILZZ - OTP Spammer{Style.RESET_ALL}")
            sys.exit(0)
        
        if choice == "4":
            show_targets()
            return main()
        
        if choice not in ["1", "2", "3"]:
            print(f"{Fore.RED}✗ Pilihan tidak valid!{Style.RESET_ALL}")
            time.sleep(1)
            return main()
        
        target = get_target()
        if not target:
            print(f"{Fore.RED}✗ Nomor tidak boleh kosong!{Style.RESET_ALL}")
            time.sleep(1)
            return main()
        
        # Normalize number
        target = re.sub(r'[^0-9]', '', target)
        if target.startswith('0'):
            target = '62' + target[1:]
        
        mode_map = {
            "1": ("Single Round", run_single_round, 5),
            "2": ("Infinite Loop", run_infinite_loop, 5),
            "3": ("Turbo Mode", run_turbo_mode, 16)
        }
        
        mode_name, engine, threads = mode_map[choice]
        
        print(f"\n{Fore.YELLOW}⚠️  Menjalankan {mode_name}...{Style.RESET_ALL}")
        print(f"{Fore.CYAN}   Tekan {Fore.RED}CTRL+C{Fore.CYAN} untuk berhenti{Style.RESET_ALL}\n")
        time.sleep(1)
        
        # Update exec data
        exec_data.update({
            'target': target,
            'threads': threads,
            'status': 'Running...',
            'progress': 0,
            'sent': 0,
            'success': 0,
            'failed': 0,
            'start_time': time.time()
        })
        
        # Run in thread with progress display
        stop_display = False
        
        def display_updater():
            tick = 0
            while not stop_display:
                show_progress(exec_data)
                time.sleep(0.2)
        
        display_thread = threading.Thread(target=display_updater, daemon=True)
        display_thread.start()
        
        def callback(name, status, detail=""):
            exec_data['last_log'] = f"{name}: {status}"
            if status == "SUCCESS":
                exec_data['success'] += 1
            elif status in ["FAIL", "ERROR", "TIMEOUT"]:
                exec_data['failed'] += 1
            exec_data['sent'] += 1
            exec_data['progress'] = min(100, int((exec_data['sent'] / exec_data['total_api']) * 100))
        
        try:
            result = engine(target=target, callback=callback)
            exec_data['status'] = 'Completed' if result else 'Failed'
        except KeyboardInterrupt:
            exec_data['status'] = 'Stopped'
            print(f"\n\n{Fore.YELLOW}⚠️ Proses dihentikan user{Style.RESET_ALL}")
        finally:
            stop_display = True
            time.sleep(0.5)
        
        show_progress(exec_data)
        print(f"\n{Fore.GREEN}✓ Proses selesai!{Style.RESET_ALL}")
        print(f"\n{Fore.YELLOW}⏎ Tekan Enter untuk kembali...{Style.RESET_ALL}")
        input()
        main()
        
    except KeyboardInterrupt:
        print(f"\n\n{Fore.GREEN}✓ Sampai jumpa!{Style.RESET_ALL}")
        print(f"{Fore.GREEN}👤 GILZZ - OTP Spammer{Style.RESET_ALL}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Fore.RED}✗ Error: {e}{Style.RESET_ALL}")
        time.sleep(2)
        main()

if __name__ == "__main__":
    main()