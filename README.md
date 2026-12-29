# AleteaVISA

Bot de Telegram que publica la misma imagen y el mismo mensaje en un grupo cada dos horas.

**Mensaje:** El grupo solo se abre por 48hs. Atento! 🔥

## Configuración

1. Agregá el bot al grupo y permitile enviar mensajes y fotos. No necesita ser administrador si los permisos del grupo permiten publicar.
2. En GitHub abrí **Settings → Secrets and variables → Actions → New repository secret**.
3. Creá estos secretos:
   - `BOT_TOKEN`: token de BotFather. Nunca lo guardes en el código ni lo compartas.
   - `CHAT_ID`: identificador numérico del grupo.

### Obtener el CHAT_ID

1. Enviá un comando al bot dentro del grupo, por ejemplo `/start`.
2. Abrí `https://api.telegram.org/botTU_TOKEN/getUpdates`, reemplazando `TU_TOKEN` por el token real, sin compartir esa URL ni su respuesta.
3. Buscá `message` → `chat` → `id`. Ese número es el `CHAT_ID`.
4. Si `getUpdates` devuelve una lista vacía, enviá otro comando y consultá de nuevo. Si el bot ya usa un webhook, `getUpdates` no funcionará hasta quitarlo.

## Activación

- El workflow programado corre cada dos horas en horas pares UTC. GitHub puede demorar algunos minutos las ejecuciones programadas.
- Para el primer envío inmediato: **Actions → Publicar en Telegram → Run workflow → Run workflow**.
- Cada ejecución manual envía otro mensaje. No la ejecutes varias veces por accidente.

La imagen que se publica está en `assets/alerta.webp`.
