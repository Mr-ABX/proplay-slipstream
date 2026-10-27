# Compared options
20 October 2026. Recommendation scoped to editable Slipstream screens, not a full security or legal audit.

| Option supplied | Finding | Decision |
|---|---|---|
| Figwright | Read/write Figma Plugin API bridge; local relay; documented Host/Origin protections; matching published server/plugin release | Installed 0.6.0 and tested server-side; awaiting live plugin connection |
| superdoccimo/figma-mcp-free | Explicitly read-only. REST path still uses API quota; local bridge captures selected content | Cannot satisfy editable canvas creation |
| PulseMCP slashdoodleart listing | Resolves to karthikyaddana/figma-mcp-free. Advertises extraction/context/token export, rather than a general editing toolkit | Less suitable for our write-heavy task |
| MCPMarket figma-24 | Describes vkhanhqui/figma-mcp-go; read/inspection/export tools listed | “Unlimited” marketing does not prove write capability or absence of all limits |
| mcpservers.org figma-mcp | Directory entry for official Figma MCP | Not a separate solution to the official quota |

Primary references:
https://github.com/awdr74100/figwright
https://github.com/superdoccimo/figma-mcp-free
https://github.com/karthikyaddana/figma-mcp-free
https://mcpmarket.com/server/figma-24
https://mcpservers.org/servers/figma-mcp

The official rate-limit documentation currently describes Starter access as 20 calls/month and paid Full/Dev limits by tier. Some linked directory pages still mention 6/month; do not reuse those stale figures.
https://developers.figma.com/docs/figma-mcp-server/rate-limits-access/

Plugin API read/write access is documented by Figma. This supports the architectural choice, not a guarantee that a particular third-party build is approved or risk-free.
https://developers.figma.com/docs/plugins/

