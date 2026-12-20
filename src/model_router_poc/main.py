from rich.console import Console
from rich.table import Table
from model_router_poc.router import route_and_execute


console = Console()

def main() -> None:
    test_queries = [
        "Namaste, aapki return policy kya hai?",
        "Hindi mein translate karo: Good morning!",
        "₹15 Lakhs salary par Old vs New Tax Regime calculate aur compare karo.",
        "Mere FastAPI async endpoint mein memory leak aa raha hai, debug kaise karu?",
    ]

    table = Table(title="Dynamic Model Routing PoC (Live Execution)")
    table.add_column("User Query", style="white", max_width=40)
    table.add_column("Routed Model", style="cyan")
    table.add_column("Latency", justify="right", style="yellow")
    table.add_column("Cost (₹)", justify="right", style="green")
    table.add_column("Router Reason", style="dim", max_width=32)

    total_dynamic_latency = 0.0
    total_dynamic_cost = 0.0
    for q in test_queries:
        res = route_and_execute(q)
        total_dynamic_latency += res.latency_sec
        total_dynamic_cost += res.cost_inr
        table.add_row(
            res.query,
            res.model_name,
            f"{res.latency_sec:.2f}s",
            f"₹{res.cost_inr:.2f}",
            res.decision.reason,
        )


    console.print(table)

    # Compare against "Always Reasoning Model" (No Routing)
    naive_latency = len(test_queries) * 1.80
    naive_cost = len(test_queries) * 0.45
    cost_saved_pct = ((naive_cost - total_dynamic_cost) / naive_cost) * 100

    console.print(
        f"\n[bold green]Dynamic Routing Total:[/bold green] "
        f"{total_dynamic_latency:.2f}s | ₹{total_dynamic_cost:.2f}"
    )
    console.print(
        f"[bold red]Always Reasoning (No Router):[/bold red] "
        f"{naive_latency:.2f}s | ₹{naive_cost:.2f}"
    )
    console.print(
        f"[bold cyan]Savings:[/bold cyan] Cost mein seedha [bold]{cost_saved_pct:.1f}%[/bold] ki bachat!\n"
    )

if __name__ == "__main__":
    main()