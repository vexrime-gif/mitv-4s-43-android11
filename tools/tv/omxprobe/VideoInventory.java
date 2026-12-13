import android.media.MediaCodecInfo;
import android.media.MediaCodecList;

public final class VideoInventory {
    public static void main(String[] args) {
        MediaCodecList codecs = new MediaCodecList(MediaCodecList.ALL_CODECS);
        for (MediaCodecInfo info : codecs.getCodecInfos()) {
            if (info.isEncoder()) continue;
            for (String type : info.getSupportedTypes()) {
                if (!type.startsWith("video/")) continue;
                System.out.println(type + " " + info.getName());
            }
        }
    }
}
