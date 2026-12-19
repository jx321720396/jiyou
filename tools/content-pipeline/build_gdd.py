"""Build a single offline edition of the Chinese design notes. Requires Markdown and beautifulsoup4."""
from pathlib import Path
from base64 import b64encode
import markdown
from bs4 import BeautifulSoup

base=Path(__file__).resolve().parents[2]/'design/gdd'
sections={'overview':'策划总览','battle':'战斗规则','campaign':'关卡与教学','album':'集邮与天体','presentation':'表现与验收','series':'系列主题','series_template':'策划模板','series_index':'系列索引','s_basic':'基础卡牌','s_chess':'国际象棋','s_stellar':'星空','s_gems':'宝石','s_landmarks':'风景名胜','s_myths':'神话传说','s_solar_terms':'二十四节气','s_zodiac':'十二生肖','s_constellations':'十二星座'}
paths={k:base/('GDD.md' if k=='overview' else f'features/{k}/design.md') for k in ('overview','battle','campaign','album','presentation')}
paths['series']=base/'features/album/series-themes.md'
paths['series_template']=base/'features/series/_template.md'
paths['series_index']=base/'features/series/README.md'
for _s in ('basic','chess','stellar','gems','landmarks','myths','solar_terms','zodiac','constellations'):
    paths['s_'+_s]=base/f'features/series/{_s}.md'
translations={'Feature index':'功能目录','Milestones':'里程碑','Decisions':'设计决策','Change log':'版本记录'}
def render(key,path):
    md=path.read_text('utf-8-sig').replace('[ASSUMPTION]','<em>提案</em>').replace('[待填]','<em>待定</em>')
    for a,b in [('**Status:** implemented','原型已实现'),('**Status:** designed','设计提案'),('**Version:**','版本'),('**Updated:**','更新'),('[GDD]','[返回总览]')]:
        md=md.replace(a,b)
    page=BeautifulSoup(markdown.markdown(md,extensions=['tables','fenced_code']),'html.parser')
    for a in page.select('a'):
        link=a['href']
        if not link.startswith('#'):
            a['href']='#'+next(k for k,v in paths.items() if (path.parent/link).resolve()==v)
    for i,img in enumerate(page.select('img')):
        data=(path.parent/img['src']).read_bytes()
        img['src']='data:image/png;base64,'+b64encode(data).decode()
    for i,h in enumerate(page.select('h2')):
        t=h.get_text()
        h['id']=t.lower().replace(' ','-') if t in translations else f'{key}-{i}'
        h.string=translations.get(t,t)
    for table in page.select('table'):
        table.wrap(page.new_tag('div',attrs={'class':'scroll'}))
        if table.th.text=='行':table['class']='board'
        for cell in table.select('th,td'):
            if cell.text in labels:cell.string=labels[cell.text]
    return f'<section id="{key}">{page}</section>'
labels=dict(zip('Feature Status Scope Summary Docs ID Date Decision Alternatives_considered Why Affects implemented designed idea'.replace('Alternatives_considered','Options').split(),'功能 状态 范围 摘要 详情 编号 日期 决定 备选 依据 影响 原型已实现 设计提案 储备'.split()))
labels['Alternatives considered']='备选'
nav=''.join(f'<a href="#{key}">{i:02d}　{name}</a>' for i,(key,name) in enumerate(sections.items()))
content=''.join(render(k,p) for k,p in paths.items())
html="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>集邮 · 游戏策划案 1.0</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f3efe6;color:#202f40;font:16px/1.85 'Microsoft YaHei',sans-serif}main{margin-left:252px;padding:0 5vw 70px;max-width:1220px}
nav{position:fixed;inset:0 auto 0 0;background:#101e35;color:#fcdda3;width:252px;padding:48px 24px}nav b{font:700 34px SimSun;letter-spacing:.24em}nav small{display:block;letter-spacing:.2em;margin:14px 0 42px;font-size:11px}
nav a{display:block;color:#eef3f7;padding:13px 4px;border-top:1px dashed #435066;font-size:15px}nav a:hover{color:#ffd589}
section{padding:42px 0 18px;border-bottom:2px solid #adc1be}h1{font:700 clamp(26px,3vw,42px)/1.4 SimSun,serif;margin:0 0 10px}h1+p{color:#536678;font-size:14px}h2{font-size:23px;margin:42px 0 12px;color:#125960}a{color:#006e75;text-decoration:none}li{margin:9px 0}li::marker{color:#9a4725;font-weight:bold}strong{color:#162846}em{display:inline-block;color:#984320;background:#ffe0c3;font:600 12px/1.7 sans-serif;padding:1px 6px;border-radius:4px;margin-right:5px}img{display:block;image-rendering:pixelated;max-width:100%;margin:22px auto;border-radius:6px}section:first-child img{width:min(100%,630px)}
.scroll{overflow:auto;margin:16px 0}table{border-collapse:collapse;width:100%;background:#fffcf6;font-size:14px;line-height:1.65}th,td{text-align:left;padding:10px;border-bottom:1px solid #dcd9cc;min-width:70px}th{color:#fff;background:#17354a;white-space:nowrap}tr:nth-child(even){background:#eaece6}td:first-child{font-weight:bold;min-width:92px}td:last-child{min-width:110px}.board td{text-align:center;color:#803b34;background:#f3dcd3}.board tr:nth-child(n+6) td{background:#dbe8ee;color:#154467}.board tr:nth-child(5) td{border-bottom:3px dashed #8e684b}.board td:first-child,.board td:last-child{font-weight:normal}.board td:not(:last-child){min-width:40px}.board th{text-align:center}
code{font-size:14px;overflow-wrap:anywhere}pre{white-space:pre-wrap;background:#dde6e5;padding:12px}p{overflow-wrap:anywhere}
@media(max-width:920px){nav{position:static;width:auto;padding:12px 16px}nav b,nav small{display:none}nav a{display:inline-block;padding:6px 9px;border:0;font-size:13px}main{margin:0}section{padding-top:24px}}
@media print{nav{display:none}body{background:white;font-size:10pt}main{margin:0;padding:0}section{break-before:page}h1,h2{break-after:avoid}tr,img{break-inside:avoid}th,td{min-width:0!important;padding:5px;white-space:normal;font-size:9pt}img{max-height:150mm}th{color:#162846}.scroll{overflow:visible}}
</style><nav><b>集邮</b><small>STAMP ALBUM　/　1.0</small>"""+nav+'</nav><main>'+content+'</main></html>'
(base/'集邮游戏策划案.html').write_text(html,'utf8')
