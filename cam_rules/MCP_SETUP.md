# Connecting Claude Code to Fusion and ToolWiz

Two MCP servers are registered in the repository's `.mcp.json`. Claude Code reads it when a session starts in the
repository folder and asks once to approve each project server.

| Server | What it gives Claude | Address |
|---|---|---|
| `autodesk-fusion` | Autodesk's own Fusion MCP server: live modeling, commands and inspection of the open Fusion document | `http://127.0.0.1:27182/mcp` |
| `toolwiz` | ToolWiz numbers and the ToolWiz add-in bridge: speeds and feeds, Setup Advisor, setup summary, apply plans | `http://127.0.0.1:5000/api/mcp` |

Both run only on the shop PC, on the same machine as Fusion. Neither needs a key; nothing secret is in `.mcp.json`.

## Set up on the shop PC

1. **Fusion MCP server.** In Fusion: Preferences > General > API, tick "Fusion MCP Server (runs locally on this
   device)". Keep Fusion open; the server stops when Fusion closes. If you change the port there, change it in
   `.mcp.json` too. ([Autodesk instructions](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_connecting_to_the_fusion_mcp_server_html.html))
2. **ToolWiz.** Start the server (`python app.py`, or `launch_toolwizard.pyw`) and run the ToolWiz add-in in Fusion
   (`python install_addin.py`, then Shift+S > Add-Ins > ToolWizFusionAddin > Run). The add-in is what lets the
   `fusion_*` tools of the ToolWiz server reach the open document.
3. **Claude Code.** Start Claude Code in the repository folder. Approve `autodesk-fusion` and `toolwiz` when asked
   (or run `/mcp` to see their status).
4. **Check.** Ask Claude to list the Fusion MCP tools and to run `fusion_get_setup_summary`. Both should see the open
   document.

### If you had a local, uncommitted `.mcp.json`

An earlier session added the Fusion server to `.mcp.json` on the shop PC without committing it. Before pulling this
change, look at your local file (`git diff .mcp.json`). If it only adds the Fusion server, discard it
(`git checkout -- .mcp.json`) and pull; the committed file now has both servers. If it has anything else (another
server, a different port), save that entry with `claude mcp add --scope local ...` so it stays on this PC, then
discard the file change and pull. Never commit keys or personal paths.

## Claude Desktop instead of Claude Code

Claude Desktop does not read `.mcp.json`. Install the "Autodesk Fusion" connector from Settings > Connectors > Browse
connectors (not the separate "Fusion Data" server).

## The cloud Fusion Data MCP server

Autodesk also offers a cloud "Fusion Data MCP" server for hubs, projects and files (Autodesk sign-in, Fusion need not
run). It is not needed for CAM work on the open document and is not registered here.

## Rules that apply

- CAM-API-005: use the running ToolWiz server's `/api/mcp`, never a stdio copy.
- CAM-API-001: after a Fusion update, re-list the Fusion MCP tools; Autodesk says the tool set can change between
  releases.
- CAM-PROC-004: preview before writing to an existing document.
