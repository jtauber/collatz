// Offline conversion of the checked SVG. Run inside this directory on macOS.
// clang -fobjc-arc -framework AppKit figure.m -o "$TMPDIR/figure"
// "$TMPDIR/figure" transition.svg supplement/transition.png
#import <AppKit/AppKit.h>

int main(int argc, const char **argv) {
    @autoreleasepool {
        if (argc != 3) return 2;
        NSImage *source = [[NSImage alloc] initWithContentsOfFile:@(argv[1])];
        if (!source || !NSEqualSizes(source.size, NSMakeSize(880, 510))) return 1;
        int w = 1760, h = 1020;
        NSBitmapImageRep *canvas = [[NSBitmapImageRep alloc]
            initWithBitmapDataPlanes:NULL pixelsWide:w pixelsHigh:h
            bitsPerSample:8 samplesPerPixel:4 hasAlpha:YES isPlanar:NO
            colorSpaceName:NSCalibratedRGBColorSpace bytesPerRow:0 bitsPerPixel:0];
        NSGraphicsContext.currentContext = [NSGraphicsContext graphicsContextWithBitmapImageRep:canvas];
        [source drawInRect:NSMakeRect(0, 0, w, h)];
        return ![[canvas representationUsingType:NSBitmapImageFileTypePNG properties:@{}]
            writeToFile:@(argv[2]) atomically:YES];
    }
}
