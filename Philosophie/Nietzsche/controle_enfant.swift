import AVFoundation
import AppKit

let film = AVURLAsset(url: URL(fileURLWithPath: "out/Nietzsche-01.mp4"))
let gen = AVAssetImageGenerator(asset: film)
gen.requestedTimeToleranceAfter = .zero
gen.requestedTimeToleranceBefore = .zero
let w = 512, h = 288
gen.maximumSize = CGSize(width: w, height: h)
let times: [Double] = [35.6, 39.1, 62.8, 68.5, 75, 82, 86, 102.8, 110, 115, 119, 125, 131, 143, 152, 158, 165, 171, 180, 191]
let rows = times.count / 4
let bmp = NSBitmapImageRep(bitmapDataPlanes:nil, pixelsWide:4*w, pixelsHigh:rows*h, bitsPerSample:8,
                           samplesPerPixel:4, hasAlpha:true, isPlanar:false, colorSpaceName:.deviceRGB,
                           bytesPerRow:0, bitsPerPixel:0)!
let context = NSGraphicsContext(bitmapImageRep:bmp)!.cgContext
for (i,t) in times.enumerated() {
    let img = try gen.copyCGImage(at: CMTime(value:Int64((t*30).rounded()),timescale:30), actualTime:nil)
    context.draw(img,in:CGRect(x:i%4*w,y:(rows-1-i/4)*h,width:w,height:h))
}
let output = URL(fileURLWithPath: "out/Apercu-01.jpg")
try bmp.representation(using:.jpeg,properties:[.compressionFactor:0.92])!.write(to:output)
