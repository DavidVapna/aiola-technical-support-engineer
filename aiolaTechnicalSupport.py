import os
import time
from aiola import AiolaClient, MicrophoneStream
from aiola.types import LiveEvents
API_KEY = 'ak_2a497bebf59b9828a39fdeff8211b188086be1d89cc0774f38610f355d9ad1c3'

def live_streaming():
    try:
        # Step 1: Generate access token
        result = AiolaClient.grant_token(
            api_key=os.getenv("AIOLA_API_KEY") or API_KEY
        )

        # Step 2: Create client
        client = AiolaClient(access_token=result["accessToken"])

        # Step 3: Use the client
        connection = client.stt.stream(lang_code="en")

        @connection.on(LiveEvents.Transcript)
        def on_transcript(data):
            print("Transcript:", data.get("transcript", data))

        @connection.on(LiveEvents.Connect)
        def on_connect():
            print("Connected to streaming service")

        @connection.on(LiveEvents.Disconnect)
        def on_disconnect():
            print("Disconnected from streaming service")

        @connection.on(LiveEvents.Error)
        def on_error(error):
            print("Streaming error:", error)

        connection.connect()

        with MicrophoneStream(channels=1, samplerate=16000, blocksize=4096) as mic:
            mic.stream_to(connection)
            # Keep the main thread alive
            while True:
                time.sleep(0.1)

    except KeyboardInterrupt:
        print("Keyboard interrupt")
    except Exception as error:
        print("Error:", error)
    finally:
        connection.disconnect()


if __name__ == "__main__":
    live_streaming()