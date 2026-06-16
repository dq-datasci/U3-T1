import sys
import subprocess
from rich.console import Console
from rich.prompt import Prompt
from rich.panel import Panel

import src.run_pipeline as run_pipeline

console = Console()


def mostrar_menu():
    console.print()
    console.print(Panel("[bold cyan]BI Simulator - Caso U3-T1 (Teoría de Decisiones)[/bold cyan]", expand=False))
    console.print("[1] Ejecutar Caso Base (Determinista) y Generar Reporte Básico (PDF)")
    console.print("[2] Ejecutar Caso Estocástico (Incertidumbre) y Generar Reporte Avanzado (PDF)")
    console.print("[3] Salir")
    console.print()


def compilar_reporte(qmd_file):
    console.print(f"[yellow]Compilando {qmd_file} con Quarto...[/yellow]")
    try:
        # Check if Quarto is installed, just in case
        result = subprocess.run(["quarto", "render", qmd_file, "--output-dir", "../output", "--to", "pdf"], check=True)
        console.print(f"[bold green]✅ Reporte {qmd_file} generado exitosamente.[/bold green]")
    except FileNotFoundError:
        console.print("[bold red]❌ Quarto no está instalado o no se encuentra en el PATH.[/bold red]")
    except subprocess.CalledProcessError:
        console.print("[bold red]❌ Error durante la compilación del reporte con Quarto.[/bold red]")


def main():
    while True:
        mostrar_menu()
        opcion = Prompt.ask("Selecciona una opción", choices=["1", "2", "3"])
        
        if opcion == "1":
            console.print("[cyan]Ejecutando simulación base...[/cyan]")
            run_pipeline.ejecutar_caso_base()
            console.print("[green]Simulación base completada. CSV generado en data/processed/simulacion_base.csv[/green]")
            compilar_reporte("reports/report_basico.qmd")
            
        elif opcion == "2":
            console.print("[cyan]Ejecutando simulación estocástica (Teoría de Decisiones)...[/cyan]")
            run_pipeline.ejecutar_caso_estocastico()
            console.print("[green]Simulación estocástica completada. CSVs generados en data/processed/[/green]")
            compilar_reporte("reports/report_avanzado.qmd")
            
        elif opcion == "3":
            console.print("[bold blue]Saliendo del simulador... ¡Hasta pronto![/bold blue]")
            sys.exit(0)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[bold blue]Saliendo del simulador...[/bold blue]")
        sys.exit(0)
