// usage: node fl.mjs calls.json   (calls = [[tool, args], ...])  or  node fl.mjs --tools
import { readFileSync, writeFileSync } from 'node:fs';
const F = 'file:///Users/cwwang/CW&T Dropbox/Che-Wei Wang/My Mac (9.local)/Documents/GitHub/Flamingo/node_modules/@modelcontextprotocol/sdk/dist/esm/client/';
const { Client } = await import(encodeURI(F + 'index.js'));
const { StreamableHTTPClientTransport } = await import(encodeURI(F + 'streamableHttp.js'));
const client = new Client({ name: 'gx', version: '0' });
await client.connect(new StreamableHTTPClientTransport(new URL(process.env.FLAMINGO_URL ?? 'http://localhost:4250/mcp')));
if (process.argv[2] === '--tools') {
  const t = await client.listTools();
  const want = process.argv.slice(3);
  for (const x of t.tools) if (!want.length || want.includes(x.name)) console.log(x.name, JSON.stringify(x.inputSchema.properties), 'req:', JSON.stringify(x.inputSchema.required ?? []));
} else {
  const calls = JSON.parse(readFileSync(process.argv[2], 'utf8'));
  const max = +(process.env.MAX ?? 1500);
  let i = 0;
  for (const [tool, args, out] of calls) {
    const res = await client.callTool({ name: tool, arguments: args ?? {} }, undefined, { timeout: 600000 });
    for (const c of res.content ?? []) {
      if (c.type === 'text') console.log(`#${i} ${tool}${res.isError ? ' ERROR' : ''}: ` + c.text.slice(0, max));
      else if (c.type === 'image' && out) { writeFileSync(out, Buffer.from(c.data, 'base64')); console.log(`#${i} image -> ${out}`); }
    }
    i++;
  }
}
await client.close();
