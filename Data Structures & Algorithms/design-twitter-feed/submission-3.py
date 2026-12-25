from collections import defaultdict
class Twitter:
    def __init__(self):
        self.users_following = defaultdict(set)
        self.posts = []

    def postTweet(self, userId, tweetId):
        self.posts.append([userId, tweetId])

    def getNewsFeed(self, userId):
        res = []
        for poster, tweetId in reversed(self.posts):
            if poster in self.users_following[userId] or poster == userId:
                res.append(tweetId)
            if len(res) >= 10:
                return res
        return res

    def follow(self, followerId, followeeId):
        self.users_following[followerId].add(followeeId)

    def unfollow(self, followerId, followeeId):
        if followeeId in self.users_following[followerId]:
            self.users_following[followerId].remove(followeeId)
