cats = [
 ("Languages", [("TypeScript","typescript"),("JavaScript","javascript"),("Python","python"),("Go","go"),("Rust","rust"),("PHP","php"),("SQL",None)]),
 ("Frontend", [("React","react"),("Next.js","nextdotjs"),("Redux Toolkit","redux"),("TanStack Query","reactquery"),("Tailwind CSS","tailwindcss"),("Tauri","tauri")]),
 ("Backend", [("Node.js","nodedotjs"),("NestJS","nestjs"),("Express","express"),("FastAPI","fastapi"),("Laravel","laravel"),("GraphQL","graphql")]),
 ("Data and search", [("PostgreSQL","postgresql"),("MongoDB","mongodb"),("Redis","redis"),("Prisma","prisma"),("TypeORM","typeorm"),("MikroORM",None),("Typesense",None)]),
 ("AI and LLM", [("LangChain","langchain"),("LangGraph","langgraph"),("RAG",None),("Vector search",None),("MCP","modelcontextprotocol"),("Claude Code","claude")]),
 ("Messaging and infra", [("RabbitMQ","rabbitmq"),("Socket.io","socketdotio"),("Pusher","pusher"),("Docker","docker"),("Kubernetes","kubernetes"),("Git","git")]),
]
def chip(n,s):
    ic = f'<img src="https://cdn.simpleicons.org/{s}">' if s else '<i></i>'
    return f'<span class="chip">{ic}{n}</span>'
cards = "".join(f'<section><h2>{t}</h2><div class="chips">{"".join(chip(*x) for x in items)}</div></section>' for t,items in cats)
html = f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600&family=IBM+Plex+Sans:wght@400;500&display=block" rel="stylesheet">
<style>
*{{margin:0;box-sizing:border-box}}
html,body{{width:1584px;background:#E8ECF0}}
body{{padding:56px 64px 60px;font-family:'IBM Plex Sans';color:#14213D;
 background-image:radial-gradient(#B8C2CF 1px,transparent 1.2px);background-size:24px 24px}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}}
section{{background:#fff;border:1.6px solid #14213D;border-radius:8px;padding:26px 26px 28px;position:relative}}
section:before{{content:"";position:absolute;left:-1.6px;top:22px;width:5px;height:28px;background:#2448C8;border-radius:0 3px 3px 0}}
h2{{font-family:'Bricolage Grotesque';font-weight:600;font-size:34px;letter-spacing:-.4px;margin-bottom:24px}}
.chips{{display:flex;flex-wrap:wrap;gap:12px}}
.chip{{display:inline-flex;align-items:center;gap:9px;padding:10px 18px 10px 14px;border:1.3px solid #C9D1DC;border-radius:6px;background:#F5F7F9;font-size:24px;font-weight:500}}
.chip img{{width:28px;height:28px}}
.chip i{{width:11px;height:11px;border-radius:50%;background:#2448C8;margin:0 6px}}
</style></head><body><div class="grid">{cards}</div></body></html>'''
open('/tmp/claude-1000/stack/stack.html','w').write(html)
