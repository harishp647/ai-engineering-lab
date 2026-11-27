# Revision notes

Project 1 REST communication; Project 2 hardware metrics; Project 3 dashboard; Project 4 AI inference.
Training learns model parameters; inference applies them. Object detection returns location and class, unlike image classification which labels the whole image.
Java comparisons: UploadFile = MultipartFile; BytesIO = byte stream; dict = Map; lifespan = startup lifecycle; lock = synchronized critical section.
Interview questions: Why load model once? Why use GPU? What is confidence? What are xyxy coordinates? Why multipart? Why base64? Why limit upload size? Why distinguish inference latency from end-to-end latency?
Checklist: confirm JetPack; verify CUDA tensor and torchvision; start API; test Swagger; upload image; verify annotated result; test CLI; observe Project 3; test invalid input. All hardware tests pending.
