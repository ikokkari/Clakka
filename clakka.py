import re
INK='#1f2a44';CREAM='#f7f3ea';TEAL='#0f766e';SKIN='#f3cda9';SKIN2='#e2ad84';WH='#fffdf7';WH2='#dfe0de';DEN='#5b75a6';DEN2='#435a87';ST='#cdd8e3';ST2='#9fb0c3';HI='#f1f6fa'
def hose(d,w,f): return f'<path d="{d}" fill="none" stroke-width="{w}"/><path d="{d}" fill="none" stroke="{f}" stroke-width="{w-12}"/>'
def fist(c,t=''): return f'<g transform="{t}"><path d="M208 422C222 416 246 420 254 430C262 432 262 444 254 446C258 454 250 460 243 457C240 466 230 466 225 461C212 464 200 456 200 440C200 430 202 425 208 422Z" fill="{c}"/><path d="M254 446Q246 447 238 443M243 457Q236 457 230 452" fill="none" stroke-width="4"/></g>'
M='matrix(-1 0 0 1 600 0)'
def arm(side,pose):
    H=side=='h'
    if pose=='hip': fore,up,hand='M160 420C178 430 200 434 220 440','M226 342C184 346 146 384 152 406C154 412 160 416 166 419',''
    elif pose=='up': fore,up,hand='M140 322C132 300 132 270 134 244','M226 346C196 372 146 370 140 330','translate(-88 384) rotate(-95) translate(-10 -258)' 
    elif pose=='scratch': fore,up,hand='M136 306C134 260 150 206 186 176','M226 346C190 372 140 360 136 314',''
    if pose=='hip': h=fist(SKIN if H else ST)
    elif pose=='up': h=f'<path d="M112 236C104 222 106 204 116 200C118 190 132 188 136 194C142 186 156 188 158 198C168 202 168 224 160 238C152 248 122 248 112 236Z" fill="{SKIN if H else ST}"/><path d="M136 194Q138 204 136 212M158 200Q158 208 154 214" fill="none" stroke-width="4"/>'
    elif pose=='scratch': h=f'<path d="M178 188C168 176 172 158 186 152C194 142 208 142 212 148C222 146 230 154 226 162C232 168 226 178 216 178C212 190 192 198 178 188Z" fill="{SKIN if H else ST}"/><path d="M212 148Q206 156 200 160M226 162Q216 164 210 170" fill="none" stroke-width="4"/>'
    if H: a=hose(fore,38,SKIN)+hose(up,50,WH)
    else:
        whole='M226 342C184 346 146 384 152 408C158 428 194 432 220 440' if pose=='hip' else up+fore[0:0]+' '+fore.replace('M','L',1)
        a=hose(whole,40,ST)+f'<path d="{whole}" fill="none" stroke-width="30" stroke-dasharray="4 10" stroke-linecap="butt"/>'
    cuff={'hip':'<path d="M174 405Q188 404 200 411Q200 434 190 456Q176 454 164 446Q174 428 174 405Z" fill="%s"/>','up':'<path d="M112 266Q134 258 158 266L160 288Q136 280 112 288Z" fill="%s"/>','scratch':'<path d="M116 262L134 238L164 256L148 284Q132 270 116 262Z" fill="%s"/>'}[pose]%(WH if H else TEAL)
    if H and pose=='up': cuff=f'<path d="M116 304Q140 294 164 302L166 330Q142 322 118 332Z" fill="{WH}"/>'
    if H and pose=='scratch': cuff=f'<path d="M112 290Q136 280 160 290L161 318Q136 310 112 318Z" fill="{WH}"/>'
    s=a+cuff+h
    if H and pose!='hip': s+=''
    if not H:
        s+=''
        s+=f'<circle cx="214" cy="344" r="23" fill="{ST}"/><circle cx="212" cy="346" r="5" fill="{INK}" stroke="none"/>'
        s=f'<g transform="{M}">{s}</g><path d="M374 338Q378 330 387 330" fill="none" stroke="{HI}" stroke-width="6"/>'
    return s
def point(): # index finger on a raised robot hand
    return f'<g transform="{M}"><path d="M144 206V146Q144 135 154 135T164 146V206" fill="{ST}"/></g>'
MOUTH=dict(
 grin=(f'<path d="M312 256C284 256 266 253 252 246C254 272 274 288 312 288Z" fill="#8c2f39"/><path d="M312 258C286 258 270 256 257 251C260 262 268 267 312 269Z" fill="{WH}" stroke="none"/><path d="M312 279C292 276 284 278 279 281Q288 286 312 286Z" fill="#e8927c" stroke="none"/><path d="M246 250Q248 242 256 241" fill="none"/>',
       f'<path d="M288 256C316 256 334 253 348 246C346 272 326 288 288 288Z" fill="{WH}"/><path d="M314 256V286M330 253V279M290 271Q324 271 342 263" fill="none" stroke-width="4"/><path d="M354 250Q352 242 344 241" fill="none"/>'),
 smirk=('<path d="M312 271C290 273 270 270 262 262" fill="none"/>','<path d="M288 271C318 274 342 266 350 248M344 242Q354 244 357 252" fill="none"/>'),
 frown=('<path d="M312 262Q276 262 260 280" fill="none"/>','<path d="M288 262Q324 262 340 280" fill="none"/>'),
 oh=('<ellipse cx="300" cy="268" rx="19" ry="19" fill="#8c2f39"/>',f'<ellipse cx="300" cy="268" rx="19" ry="19" fill="{WH}"/><path d="M302 262H318M302 274H318" fill="none" stroke-width="4"/>'),
 wavy=('<path d="M256 272Q270 260 284 268T312 266" fill="none"/>','<path d="M288 266L302 266L314 274L326 262L342 270" fill="none"/>'))
def eyes(k):
    lens=lambda dx,dy,r:f'<circle cx="336" cy="211" r="22" fill="{WH}"/><circle cx="{336+dx}" cy="{211+dy}" r="{r}" fill="{TEAL}" stroke="none"/><circle cx="{340+dx}" cy="{206+dy}" r="{r*.38:.1f}" fill="{WH}" stroke="none"/>'
    eye=lambda dx,dy,s=1:f'<ellipse cx="{268+dx}" cy="{215+dy}" rx="{9.5*s:.1f}" ry="{14*s:.1f}" fill="{INK}" stroke="none"/><circle cx="{271.5+dx}" cy="{209+dy}" r="4" fill="{WH}" stroke="none"/>'
    if k=='open': return eye(0,0),lens(0,0,13)
    if k=='wide': return f'<ellipse cx="268" cy="212" rx="17" ry="21" fill="{WH}" stroke-width="5"/><circle cx="270" cy="213" r="7" fill="{INK}" stroke="none"/>',lens(0,0,8)
    if k=='aside': return eye(5,-5),lens(6,-7,12)
    if k=='half': return eye(0,0)+f'<path d="M254 194H282V211H254Z" fill="{SKIN}" stroke="none"/><path d="M255 211H282" fill="none"/>',lens(0,2,13)+f'<path d="M314 210A22 22 0 0 1 358 210Z" fill="{ST2}"/>'
    if k=='happy': return '<path d="M254 218Q268 200 282 218" fill="none" stroke-width="7"/>',f'<circle cx="336" cy="211" r="22" fill="{WH}"/><path d="M325 217Q336 202 347 217" fill="none" stroke="{TEAL}" stroke-width="7"/>'
def brows(h,r):
    hb=f'<path d="M246 192C254 178 272 176 284 185C272 183 258 186 246 192Z" fill="{INK}" stroke-width="3" transform="translate(0 {h[0]}) rotate({h[1]} 265 186)"/>'
    rb=f'<path d="M314 184Q336 172 358 185" fill="none" stroke-width="7" transform="translate(0 {r[0]}) rotate({r[1]} 336 180)"/>'
    return hb,rb
E=dict( # eyes, human brow (dy,rot), robot brow, mouth, human arm, robot arm, extra
 proud=('open',(0,0),(0,0),'grin','hip','hip'),
 puzzled=('aside',(-4,-8),(6,-10),'wavy','scratch','hip'),
 smug=('half',(6,8),(-2,-6),'smirk','hip','hip'),
 shocked=('wide',(-8,-8),(-10,8),'oh','up','up'),
 eureka=('open',(-7,-4),(-7,4),'grin','hip','point'),
 grumpy=('half',(10,20),(9,-18),'frown','hip','hip'),
 delighted=('happy',(-3,0),(-3,0),'grin','up','up'))
def clakka(k,uid='',size=300,style='',label=True):
    ey,hb,rb,mo,ha,ra=E[k];he,re_=eyes(ey);hB,rB=brows(hb,rb);hm,rm=MOUTH[mo]
    pt=ra=='point'; ra='up' if pt else ra
    u='ck'+k+uid
    H=f'''<path d="M274 280V322H326V280Z" fill="{SKIN}"/><path d="M275 292Q286 306 312 307V318H275Z" fill="{SKIN2}" stroke="none"/>
<path d="M312 312L268 309C232 312 206 322 204 348C206 392 216 430 210 505H312Z" fill="{WH}"/><path d="M208 352C210 392 220 430 214 505H232C236 440 226 392 222 346Z" fill="{WH2}" stroke="none"/>
<path d="M210 505C214 470 216 446 215 432C228 438 240 436 246 428L250 374C266 380 284 382 312 382V505Z" fill="{DEN}"/><path d="M213 505C217 470 218 450 218 437C230 441 242 438 249 431L252 505Z" fill="{DEN2}" stroke="none"/>
<path d="M240 314C244 338 244 358 246 390L270 392C270 360 264 334 256 310Z" fill="{DEN}"/><path d="M312 404H276V432Q278 446 312 448" fill="none" stroke-width="4"/><circle cx="258" cy="386" r="8" fill="{CREAM}" stroke-width="4"/><path d="M272 303L262 314L280 342L312 320Z" fill="{WH}"/>
{arm('h',ha) if ha!='scratch' else ''}
<path d="M226 206C206 194 194 210 200 228C204 242 216 248 228 242Z" fill="{SKIN}"/><path d="M212 214Q206 222 214 232" fill="none" stroke-width="4"/>
<path d="M312 300C262 301 232 288 222 256C214 226 216 180 236 152H312Z" fill="{SKIN}"/><path d="M312 297C264 298 236 285 226 256C222 240 220 224 221 208C230 240 242 276 312 283Z" fill="{SKIN2}" stroke="none"/>
<path d="M218 214C200 186 202 146 232 134C246 116 276 116 312 120V156C284 168 262 166 248 164C244 182 238 200 230 214Q224 220 218 214Z" fill="{INK}"/><path d="M224 164C228 150 240 142 252 140M264 134Q274 131 284 132" fill="none" stroke="#7186b3" stroke-width="6"/>
{he}{hB}<ellipse cx="240" cy="243" rx="11" ry="8" fill="#e8927c" opacity=".6" stroke="none"/><path d="M294 220C284 222 281 231 285 238C289 244 295 244 312 243" fill="none"/>{hm}
{arm('h',ha) if ha=='scratch' else ''}'''
    Rr=f'''<path d="M274 280V322H326V280Z" fill="{ST2}"/><path d="M288 306H326" stroke-width="4"/>
<path d="M288 312H346C380 312 398 326 397 352C394 396 386 430 390 505H288Z" fill="{ST}"/><path d="M392 352C390 396 380 430 385 505H366C364 440 374 396 374 348Z" fill="{ST2}" stroke="none"/><path d="M288 436C330 438 360 436 387 430" fill="none"/>
<path d="M318 326Q340 324 356 328" fill="none" stroke="{HI}" stroke-width="7"/><path d="M322 344H362Q370 344 370 352V404Q370 412 362 412H322Q314 412 314 404V352Q314 344 322 344Z" fill="{CREAM}"/><path d="M324 378A18 18 0 0 1 360 378Z" fill="{TEAL}" stroke-width="4"/><path d="M342 377L350 367" stroke="{WH}" stroke-width="4"/><circle cx="328" cy="396" r="6" fill="#e8927c" stroke-width="3.5"/><path d="M344 396H358" stroke-width="5"/><circle cx="324" cy="456" r="4.5" fill="{INK}" stroke="none"/><circle cx="348" cy="455" r="4.5" fill="{INK}" stroke="none"/>
{point() if pt else ''}{arm('r',ra)}
<path d="M388 216H400Q408 216 408 224V240Q408 248 400 248H388Z" fill="{TEAL}"/><path d="M400 216C400 198 412 196 410 178" fill="none"/><circle cx="410" cy="170" r="10" fill="{TEAL}"/><circle cx="407" cy="167" r="3" fill="{WH}" stroke="none"/>
<path d="M288 126C340 124 374 128 382 154C390 190 390 232 383 268C376 294 346 301 288 300Z" fill="{ST}"/><path d="M288 297C344 298 372 292 379 267C384 244 386 220 385 196C376 240 372 278 288 284Z" fill="{ST2}" stroke="none"/><path d="M318 141Q350 139 362 150" fill="none" stroke="{HI}" stroke-width="8"/><path d="M288 164C330 162 360 164 384 170" fill="none" stroke-width="4"/>
{re_}{rB}<path d="M288 219H306Q314 219 314 226V236Q314 243 306 243H288Z" fill="{ST2}"/>{rm}<circle cx="368" cy="182" r="4" fill="{INK}" stroke="none"/><circle cx="368" cy="262" r="4" fill="{INK}" stroke="none"/>'''
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="96 104 408 376" width="{size}" height="{round(size*376/408)}" class="clakka" role="img" aria-label="Clakka the half-human, half-robot mascot looking {k}" style="{style}"><defs><clipPath id="{u}l"><path d="M0 0H300V472H0Z"/></clipPath><clipPath id="{u}r"><path d="M300 0H600V472H300Z"/></clipPath></defs><g stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"><g clip-path="url(#{u}l)">{H}</g><g clip-path="url(#{u}r)">{Rr}</g><path d="M209 473H391" fill="none" stroke-width="8"/></g></svg>'''
    s=re.sub(r'\s*\n\s*','',s)
    return _thumb(s) if pt else s
def _thumb(s): # fold the thumb across the fist of the pointing hand
    return s.replace('<path d="M136 194Q138 204 136 212M158 200Q158 208 154 214" fill="none" stroke-width="4"/>','<path d="M136 194Q138 204 136 210" fill="none" stroke-width="4"/><path d="M165 222C158 210 142 212 130 218C120 223 124 236 135 234C143 233 149 232 155 236" fill="#cdd8e3" stroke-width="5"/>')
