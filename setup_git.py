#!/usr/bin/env python3
"""
setup_git.py - Script para configuração automática de repositório Git
Funciona em Windows, Linux e macOS
"""

import os
import subprocess
import sys
from pathlib import Path

class Colors:
    """Códigos de cores para terminal"""
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    END = '\033[0m'
    BOLD = '\033[1m'

def print_color(text, color):
    """Imprime texto colorido no terminal"""
    print(f"{color}{text}{Colors.END}")

def run_command(command, check=True):
    """Executa um comando no sistema operacional"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, check=check)
        return result.returncode == 0, result.stdout, result.stderr
    except subprocess.CalledProcessError as e:
        return False, e.stdout, e.stderr

def check_git_installed():
    """Verifica se o Git está instalado"""
    success, stdout, stderr = run_command("git --version", check=False)
    if not success:
        print_color("Erro: Git não está instalado ou não está no PATH.", Colors.RED)
        print_color("Por favor, instale o Git primeiro: https://git-scm.com/", Colors.YELLOW)
        return False
    return True

def get_repo_name():
    """Solicita e valida o nome do repositório"""
    print_color("=" * 50, Colors.BLUE)
    print_color("CONFIGURAÇÃO DO REPOSITÓRIO GIT", Colors.BLUE)
    print_color("=" * 50, Colors.BLUE)
    
    while True:
        repo_name = input("Digite o nome do repositório: ").strip()
        if repo_name:
            # Remove caracteres inválidos para nome de repositório
            repo_name = "".join(c for c in repo_name if c not in r'<>:"/\|?*')
            return repo_name
        else:
            print_color("Erro: Nome do repositório não pode estar vazio!", Colors.RED)

def init_git_repo():
    """Inicializa o repositório Git"""
    print_color("Inicializando repositório Git...", Colors.BLUE)
    success, stdout, stderr = run_command("git init")
    if success:
        print_color("Repositório Git inicializado com sucesso!", Colors.GREEN)
        return True
    else:
        print_color(f"Falha ao inicializar repositório Git: {stderr}", Colors.RED)
        return False

def add_files_to_staging():
    """Adiciona arquivos ao staging area"""
    print_color("Adicionando arquivos ao staging...", Colors.BLUE)
    success, stdout, stderr = run_command("git add .")
    if success:
        # Verifica se há arquivos para commitar
        success_check, stdout_check, stderr_check = run_command("git diff --cached --quiet", check=False)
        if not success_check:
            print_color("Arquivos adicionados ao staging!", Colors.GREEN)
            return True
        else:
            print_color("Nenhum arquivo modificado para commitar.", Colors.YELLOW)
            return False
    else:
        print_color(f"Erro ao adicionar arquivos: {stderr}", Colors.RED)
        return False

def configure_user_info():
    """Configura informações do usuário do Git"""
    configure = input("Deseja configurar nome e email do Git? (s/N): ").strip().lower()
    if configure in ['s', 'sim', 'y', 'yes']:
        user_name = input("Digite seu nome: ").strip()
        user_email = input("Digite seu email: ").strip()
        
        if user_name:
            run_command(f'git config user.name "{user_name}"')
        if user_email:
            run_command(f'git config user.email "{user_email}"')
        
        print_color("Informações do usuário configuradas!", Colors.GREEN)

def make_initial_commit(repo_name):
    """Faz o commit inicial"""
    commit_message = f"Initial commit: {repo_name}"
    print_color("Fazendo primeiro commit...", Colors.BLUE)
    success, stdout, stderr = run_command(f'git commit -m "{commit_message}"', check=False)
    if success:
        print_color(f"Primeiro commit realizado com sucesso!", Colors.GREEN)
        print_color(f"Mensagem do commit: {commit_message}", Colors.CYAN)
        return True
    else:
        print_color("Nenhum arquivo para commitar ou commit vazio.", Colors.YELLOW)
        return False

def show_repo_status():
    """Mostra o status do repositório"""
    print_color("\nStatus do repositório:", Colors.BLUE)
    run_command("git status", check=False)

def add_remote_repository():
    """Adiciona um repositório remoto"""
    add_remote = input("Deseja adicionar um repositório remoto? (s/N): ").strip().lower()
    if add_remote in ['s', 'sim', 'y', 'yes']:
        remote_url = input("Digite a URL do repositório remoto: ").strip()
        if remote_url:
            success, stdout, stderr = run_command(f"git remote add origin {remote_url}")
            if success:
                print_color("Repositório remoto configurado!", Colors.GREEN)
                
                # Verifica se há commits para fazer push
                success_check, stdout_check, stderr_check = run_command("git log -1", check=False)
                if success_check:
                    do_push = input("Deseja fazer push para o repositório remoto? (s/N): ").strip().lower()
                    if do_push in ['s', 'sim', 'y', 'yes']:
                        # Obtém o nome do branch atual
                        success_branch, stdout_branch, stderr_branch = run_command("git branch --show-current")
                        if success_branch:
                            branch_name = stdout_branch.strip()
                            print_color("Fazendo push para o repositório remoto...", Colors.BLUE)
                            run_command(f"git push -u origin {branch_name}")
            else:
                print_color(f"Erro ao adicionar repositório remoto: {stderr}", Colors.RED)
        else:
            print_color("URL do repositório remoto não fornecida.", Colors.YELLOW)

def main():
    """Função principal"""
    try:
        # Verifica se o Git está instalado
        if not check_git_installed():
            sys.exit(1)
        
        # Obtém o nome do repositório
        repo_name = get_repo_name()
        
        # Inicializa o repositório Git
        if not init_git_repo():
            sys.exit(1)
        
        # Adiciona arquivos ao staging
        has_files = add_files_to_staging()
        
        # Configura informações do usuário
        configure_user_info()
        
        # Faz o commit inicial se houver arquivos
        if has_files:
            make_initial_commit(repo_name)
        
        # Mostra o status do repositório
        show_repo_status()
        
        # Mostra informações do repositório
        current_dir = os.getcwd()
        success_branch, stdout_branch, stderr_branch = run_command("git branch --show-current", check=False)
        branch_name = stdout_branch.strip() if success_branch else "main"
        
        print_color("\nInformações do repositório:", Colors.BLUE)
        print(f"Nome: {repo_name}")
        print(f"Diretório: {current_dir}")
        print(f"Branch: {branch_name}")
        
        # Adiciona repositório remoto
        add_remote_repository()
        
        print_color("=" * 50, Colors.GREEN)
        print_color("CONFIGURAÇÃO DO GIT CONCLUÍDA!", Colors.GREEN)
        print_color(f"Repositório: {repo_name}", Colors.GREEN)
        print_color("=" * 50, Colors.GREEN)
        
    except KeyboardInterrupt:
        print_color("\nOperação cancelada pelo usuário.", Colors.RED)
        sys.exit(1)
    except Exception as e:
        print_color(f"Erro inesperado: {e}", Colors.RED)
        sys.exit(1)

if __name__ == "__main__":
    main()