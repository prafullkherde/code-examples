public class ExampleTest {
    // A fake service used for testing; records the last message sent
    private static class FakeMessageService implements Main.MessageService {
        String lastMessage = null;
        @Override
        public void sendMessage(String message) {
            lastMessage = message;
        }
    }

    public static void main(String[] args) {
        // Arrange
        FakeMessageService fakeService = new FakeMessageService();
        Main.Greeter greeter = new Main.Greeter(fakeService);

        // Act
        greeter.greet("TestUser");

        // Assert
        if (fakeService.lastMessage == null) {
            throw new AssertionError("Message was not sent");
        }
        if (!java.util.Objects.equals(fakeService.lastMessage, "Hello, TestUser!")) {
            throw new AssertionError("Unexpected message: " + fakeService.lastMessage);
        }

        System.out.println("All tests passed!");
    }
}
