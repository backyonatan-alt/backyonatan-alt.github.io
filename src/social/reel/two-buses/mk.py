import base64,os
B=lambda p:base64.b64encode(open(p,'rb').read()).decode();F='/home/claude/fonts/node_modules/@fontsource/heebo/files/heebo-';ff=''
for w in (500,700,800):
  for s,r in (('hebrew','U+0590-05FF,U+200F'),('latin','U+0000-024F,U+2000-200E,U+2010-206F')):
    q=f'{F}{s}-{w}-normal.woff2'
    if os.path.exists(q): ff+=f"@font-face{{font-family:Heebo;font-weight:{w};src:url(data:font/woff2;base64,{B(q)});unicode-range:{r}}}"
open('v2.html','w').write(open('v.html').read().replace('FONTS',ff).replace('ROUTE',open('route.json').read()))
