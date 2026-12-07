"""Comandos de consola de la app (se ejecutan con `flask <comando>`)."""
import click

from .models import ContactMessage


def register_cli(app):
    @app.cli.command("mensajes")
    @click.option("-n", "--ultimos", type=click.IntRange(min=1), default=None,
                  help="Muestra solo los N mensajes más recientes.")
    def mensajes(ultimos):
        """Lista los mensajes del formulario de contacto, del más reciente al más antiguo."""
        consulta = ContactMessage.query.order_by(ContactMessage.creado_en.desc(),
                                                 ContactMessage.id.desc())
        total = consulta.count()
        if ultimos:
            consulta = consulta.limit(ultimos)
        filas = consulta.all()
        if not filas:
            click.echo("No hay mensajes guardados.")
            return
        for m in filas:
            click.echo(f"#{m.id} · {m.creado_en:%Y-%m-%d %H:%M} UTC · {m.nombre} <{m.email}>")
            for linea in m.mensaje.splitlines() or [""]:
                click.echo(f"    {linea}")
            click.echo()
        click.echo(f"Mostrando {len(filas)} de {total} mensajes.")
