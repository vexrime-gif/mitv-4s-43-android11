import android.media.MediaCodec;
import android.media.MediaExtractor;
import android.media.MediaFormat;
import android.os.SystemClock;

public final class DecodeCheck {
    private static void decode(String path, String name) throws Exception {
        MediaExtractor source = new MediaExtractor();
        MediaCodec decoder = null;
        try {
            source.setDataSource(path);
            source.selectTrack(0);
            MediaFormat format = source.getTrackFormat(0);
            decoder = name.equals("auto") ? MediaCodec.createDecoderByType(format.getString(MediaFormat.KEY_MIME))
                                          : MediaCodec.createByCodecName(name);
            decoder.configure(format, null, null, 0);
            decoder.start();
            MediaCodec.BufferInfo info = new MediaCodec.BufferInfo();
            int frames = 0;
            boolean ended = false;
            long start = SystemClock.elapsedRealtime();
            while (SystemClock.elapsedRealtime() - start < 15000) {
                int input = ended ? -1 : decoder.dequeueInputBuffer(1000);
                if (input >= 0) {
                    int bytes = source.readSampleData(decoder.getInputBuffer(input), 0);
                    ended = bytes < 0;
                    decoder.queueInputBuffer(input, 0, Math.max(bytes, 0), ended ? 0 : source.getSampleTime(),
                                             ended ? MediaCodec.BUFFER_FLAG_END_OF_STREAM : 0);
                    if (!ended) source.advance();
                }
                int output = decoder.dequeueOutputBuffer(info, 3000);
                if (output >= 0) {
                    if (info.size > 0) frames++;
                    decoder.releaseOutputBuffer(output, false);
                    if ((info.flags & MediaCodec.BUFFER_FLAG_END_OF_STREAM) != 0) {
                        System.out.println(name + " -> " + decoder.getName() + " frames=" + frames
                                + " elapsed_ms=" + (SystemClock.elapsedRealtime() - start));
                        return;
                    }
                }
            }
            throw new IllegalStateException("timeout after " + frames + " frames");
        } finally {
            source.release();
            if (decoder != null) decoder.release();
        }
    }

    public static void main(String[] args) {
        for (int i = 0; i < args.length; i += 2) {
            try {
                decode(args[i], args[i + 1]);
            } catch (Exception error) {
                System.out.println(args[i + 1] + " failed " + error);
            }
        }
    }
}
