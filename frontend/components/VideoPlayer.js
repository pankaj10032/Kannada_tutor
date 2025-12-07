import ReactPlayer from 'react-player';
import { useState } from 'react';

export default function VideoPlayer({ url }) {
  const [error, setError] = useState(false);

  if (error || !url) {
    return (
      <div className="w-full aspect-video bg-gray-200 rounded-lg flex items-center justify-center">
        <div className="text-center">
          <p className="text-gray-600 mb-2">ವೀಡಿಯೊ ಲೋಡ್ ಆಗುತ್ತಿದೆ...</p>
          <p className="text-sm text-gray-500">
            ವೀಡಿಯೊ ಉತ್ಪಾದನೆ ಪ್ರಕ್ರಿಯೆಯಲ್ಲಿದೆ. ಸ್ವಲ್ಪ ನಂತರ ಪುನಃ ಪ್ರಯತ್ನಿಸಿ.
          </p>
        </div>
      </div>
    );
  }

  return (
    <div className="w-full aspect-video bg-black rounded-lg overflow-hidden">
      <ReactPlayer
        url={url}
        width="100%"
        height="100%"
        controls
        playing={false}
        onError={() => setError(true)}
        config={{
          file: {
            attributes: {
              controlsList: 'nodownload',
            },
          },
        }}
      />
    </div>
  );
}

