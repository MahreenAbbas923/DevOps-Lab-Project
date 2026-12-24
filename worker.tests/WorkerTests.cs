using Xunit;
using Newtonsoft.Json;

namespace WorkerTests
{
    public class VoteTests
    {
        // TC-07: Verify voter ID
        [Fact]
        public void TestVoterId()
        {
            string json =
                "{\"voter_id\":\"123\",\"vote\":\"a\"}";

            var result = Worker.Program.ParseVote(json);

            Assert.Equal("123", result.voter_id);
        }

        // TC-08: Verify vote extraction
        [Fact]
        public void TestVoteValue()
        {
            string json =
                "{\"voter_id\":\"456\",\"vote\":\"b\"}";

            var result = Worker.Program.ParseVote(json);

            Assert.Equal("b", result.vote);
        }

        // TC-09: Verify invalid JSON handling
        [Fact]
        public void TestInvalidJson()
        {
            string json = "invalid json";

            Assert.ThrowsAny<JsonException>(() =>
                Worker.Program.ParseVote(json));
        }
    }
}
