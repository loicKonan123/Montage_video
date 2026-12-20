import AVFoundation
import AppKit
let asset=AVURLAsset(url: URL(fileURLWithPath:"out/Nietzsche.mp4"))
let gen=AVAssetImageGenerator(asset:asset)
gen.maximumSize=CGSize(width:576,height:324)
gen.requestedTimeToleranceAfter = .zero
gen.requestedTimeToleranceBefore = .zero
struct Timeline: Decodable {
    let anchors: [[Double]]
    let fps: Int32
}
let timeline = try JSONDecoder().decode(Timeline.self, from: Data(contentsOf: URL(fileURLWithPath:"src/rythme.json")))
var times: [Double] = []
for i in [0,1,2,3,5,6,7,8,9,11,12,13] {
    let start: Double = timeline.anchors[i+1][0]
    let end: Double = timeline.anchors[i+2][0]
    times.append((start+end)*0.5)
}
let bmp=NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:1152,pixelsHigh:1944,bitsPerSample:8,samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,bytesPerRow:0,bitsPerPixel:0)!
let c=NSGraphicsContext(bitmapImageRep:bmp)!.cgContext
for (i,t) in times.enumerated(){
 let img=try gen.copyCGImage(at:CMTime(value:Int64((t*Double(timeline.fps)).rounded()),timescale:timeline.fps),actualTime:nil)
 c.draw(img,in:CGRect(x:(i%2)*576,y:(5-i/2)*324,width:576,height:324))
}
try bmp.representation(using:.jpeg,properties:[.compressionFactor:0.9])!.write(to:URL(fileURLWithPath:"out/Apercu.jpg"))
