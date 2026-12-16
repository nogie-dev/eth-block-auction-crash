// macOS command-line renderer for the static G3 charts. No GUI, fonts or data downloads.
import Foundation
import CoreGraphics
import CoreText
import ImageIO

struct Mark: Decodable {
    let kind: String
    let points: [CGFloat]
    let ink: String
    let size: CGFloat
    let opacity: CGFloat
    let text: String?
    let align: String?
    let bold: Bool?
}

struct Chart: Decodable {
    let width, height: Int
    let marks: [Mark]
}

func color(_ hex: String, _ opacity: CGFloat) -> CGColor {
    let rgb = UInt32(hex, radix:16)!
    return CGColor(red:CGFloat(rgb >> 16) / 255, green:CGFloat(rgb >> 8 & 255) / 255,
                   blue:CGFloat(rgb & 255) / 255, alpha:opacity)
}

func png(_ chart: Chart) -> String {
    let scale = 2
    let w = chart.width, h = chart.height
    let g = CGContext(data:nil, width:w*scale, height:h*scale, bitsPerComponent:8, bytesPerRow:0,
                      space:CGColorSpace(name:CGColorSpace.sRGB)!,
                      bitmapInfo:CGImageAlphaInfo.premultipliedLast.rawValue)!
    g.scaleBy(x:CGFloat(scale), y:CGFloat(scale))
    g.setLineJoin(.round)
    for m in chart.marks {
        let p = m.points, x = p[0], y = CGFloat(h) - p[1]
        let ink = color(m.ink, m.opacity)
        g.setFillColor(ink)
        switch m.kind {
        case "rect":
            g.fill(CGRect(x:x, y:y-p[3], width:p[2], height:p[3]))
        case "dot":
            g.fillEllipse(in:CGRect(x:x-m.size, y:y-m.size, width:2*m.size, height:2*m.size))
        case "line", "area":
            g.setStrokeColor(ink)
            g.setLineWidth(m.size)
            g.move(to:CGPoint(x:x, y:y))
            for i in stride(from:2, to:p.count, by:2) {
                g.addLine(to:CGPoint(x:p[i], y:CGFloat(h)-p[i+1]))
            }
            if m.kind == "area" {
                g.closePath()
                g.fillPath()
            } else {
                g.strokePath()
            }
        case "text":
            let name = m.bold == true ? "AppleSDGothicNeo-Bold" : "AppleSDGothicNeo-Medium"
            let font = CTFontCreateWithName(name as CFString, m.size, nil)
            let attrs: [NSAttributedString.Key:Any] = [
                NSAttributedString.Key(kCTFontAttributeName as String): font,
                NSAttributedString.Key(kCTForegroundColorAttributeName as String): ink
            ]
            let label = NSAttributedString(string:m.text!, attributes:attrs)
            let line = CTLineCreateWithAttributedString(label)
            let width = CGFloat(CTLineGetTypographicBounds(line, nil, nil, nil))
            let dx = m.align == "right" ? width : (m.align == "center" ? width/2 : 0)
            precondition(x-dx >= 0 && x-dx+width <= CGFloat(w) && y > 0 && y+m.size <= CGFloat(h),
                         "Out of bounds: \(m.text!)")
            g.textMatrix = .identity
            g.textPosition = CGPoint(x:x-dx, y:y)
            CTLineDraw(line, g)
        default: fatalError("Unsupported mark")
        }
    }
    let data = NSMutableData()
    let output = CGImageDestinationCreateWithData(data, "public.png" as CFString, 1, nil)!
    CGImageDestinationAddImage(output, g.makeImage()!, nil)
    precondition(CGImageDestinationFinalize(output))
    return data.base64EncodedString()
}

let charts = try JSONDecoder().decode([Chart].self, from:FileHandle.standardInput.readDataToEndOfFile())
FileHandle.standardOutput.write(try JSONEncoder().encode(charts.map(png)))
