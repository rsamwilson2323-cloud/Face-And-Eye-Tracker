import cv2
import mediapipe as mp

# Mediapipe initialization
mp_face_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils

# Correct face connections
FACE_CONNECTIONS = mp_face_mesh.FACEMESH_TESSELATION  # Use tessellation instead of FACE_CONNECTIONS

# Colors
BLUE = (255, 0, 0)
RED = (0, 0, 255)
GREEN = (0, 255, 0)

# Eye landmark indices (MediaPipe)
LEFT_EYE = [
    33, 133, 160, 159, 158, 157, 173,
    155, 154, 153, 145, 144, 163, 7
]
RIGHT_EYE = [
    263, 362, 387, 386, 385, 384, 398,
    382, 381, 380, 374, 373, 390, 249
]

# Open Camera
cap = cv2.VideoCapture(0)

with mp_face_mesh.FaceMesh(
    max_num_faces=5,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
) as face_mesh:

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(rgb)

        if results.multi_face_landmarks:
            for faceLms in results.multi_face_landmarks:

                # Draw RED mesh lines + BLUE landmark dots
                mp_drawing.draw_landmarks(
                    image=frame,
                    landmark_list=faceLms,
                    connections=FACE_CONNECTIONS,
                    landmark_drawing_spec=mp_drawing.DrawingSpec(
                        color=BLUE, thickness=1, circle_radius=1
                    ),
                    connection_drawing_spec=mp_drawing.DrawingSpec(
                        color=RED, thickness=1
                    )
                )

                # Draw GREEN eye points
                for idx in LEFT_EYE + RIGHT_EYE:
                    lm = faceLms.landmark[idx]
                    x, y = int(lm.x * w), int(lm.y * h)
                    cv2.circle(frame, (x, y), 2, GREEN, -1)

        cv2.imshow("Face Tracker with Joins", frame)

        if cv2.waitKey(1) == 13:  # ENTER key to exit
            break

cap.release()
cv2.destroyAllWindows()
