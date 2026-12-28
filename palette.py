#!/usr/bin/env python3
import argparse,colorsys,json,sys
def hex_to_hsl(h):
    h=h.lstrip('#');r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)];hue,l,s=colorsys.rgb_to_hls(r,g,b);return hue,s,l
def hsl_to_hex(hue,s,l):
    r,g,b=colorsys.hls_to_rgb(hue%1,l,s);return '#%02X%02X%02X'%(round(r*255),round(g*255),round(b*255))
def palette(base,scheme="analogous"):
    hue,s,l=hex_to_hsl(base)
    offsets={"complementary":[0,.5],"analogous":[-.08,-.04,0,.04,.08],"triadic":[0,1/3,2/3],"split":[0,.42,.58],"monochromatic":[0,0,0,0]}.get(scheme,[0])
    if scheme=="monochromatic":return [hsl_to_hex(hue,s,x) for x in (.25,.4,.55,.7,.85)]
    return [hsl_to_hex(hue+o,s,l) for o in offsets]
def main():
    a=argparse.ArgumentParser();a.add_argument("color",help="#0EA5E9");a.add_argument("--scheme",default="analogous",choices=["complementary","analogous","triadic","split","monochromatic"]);x=a.parse_args()
    print(json.dumps({"base":x.color,"scheme":x.scheme,"colors":palette(x.color,x.scheme)},indent=2));return 0
if __name__=="__main__":sys.exit(main())
