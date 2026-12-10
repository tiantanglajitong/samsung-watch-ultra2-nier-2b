import java.awt.image.BufferedImage;
import javax.imageio.ImageIO;
import java.io.File;
/** Measures lit pixels of an ambient PNG; the caller must label its source. Does not modify images. */
class PixelCoverage {
    public static void main(String[] args) throws Exception {
        BufferedImage im = ImageIO.read(new File(args[0]));
        long inside=0, lit=0, above40=0;
        double cx=im.getWidth()/2.0, cy=im.getHeight()/2.0, r=Math.min(cx,cy);
        for(int y=0;y<im.getHeight();y++) for(int x=0;x<im.getWidth();x++) {
            if(Math.hypot(x+.5-cx,y+.5-cy)>r) continue;
            inside++;
            int rgb=im.getRGB(x,y), peak=Math.max((rgb>>16)&255, Math.max((rgb>>8)&255,rgb&255));
            if(peak>0) lit++;
            if(peak>40) above40++;
        }
        System.out.printf("Image: %s%nResolution: %dx%d%nCircle pixels: %d%nAny nonblack: %d (%.4f%%)%nPeak > 40: %d (%.4f%%)%n",args[0],im.getWidth(),im.getHeight(),inside,lit,100.0*lit/inside,above40,100.0*above40/inside);
        if(100.0*lit/inside>15) throw new IllegalStateException("AOD exceeds 15% lit pixels");
    }
}
