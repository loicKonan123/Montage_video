import AVFoundation
import AppKit
let asset=AVURLAsset(url: URL(fileURLWithPath:"out/Paie-Intro.mp4"))
let gen=AVAssetImageGenerator(asset:asset)
gen.maximumSize=CGSize(width:576,height:324)
gen.requestedTimeToleranceAfter = .zero
gen.requestedTimeToleranceBefore = .zero
let times=[1.55,4.2,7.2,11.15,13.3,14.9,16.6,23.65,26.3,29.3,31.8,34.8]
let bmp=NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:1152,pixelsHigh:1944,bitsPerSample:8,samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,bytesPerRow:0,bitsPerPixel:0)!
let c=NSGraphicsContext(bitmapImageRep:bmp)!.cgContext
for (i,t) in times.enumerated(){
 let img=try gen.copyCGImage(at:CMTime(seconds:t,preferredTimescale:30),actualTime:nil)
 c.draw(img,in:CGRect(x:(i%2)*576,y:(5-i/2)*324,width:576,height:324))
}
try bmp.representation(using:.jpeg,properties:[.compressionFactor:0.9])!.write(to:URL(fileURLWithPath:"out/Apercu.jpg"))
