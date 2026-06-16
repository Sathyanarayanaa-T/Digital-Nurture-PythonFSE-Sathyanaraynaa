// MongoDB shell (mongosh) queries for the 'feedback' collection in 'college_nosql' database.
// File: Module3_DatabaseIntegration/mongodb_queries.js

// Switch to the target database
use college_nosql;

// ============================================================================
// 1. Data Insertion
// Insert 3 sample feedback documents for 'CS101' and 2 for 'CS102' with varying ratings and tags.
// ============================================================================
db.feedback.insertMany([
  {
    student_id: 1,
    course_code: "CS101",
    semester: "2022-ODD",
    rating: 5,
    comments: "Excellent introduction to Data Structures! The projects were highly practical.",
    tags: ["engaging", "practical"],
    submitted_at: ISODate("2022-12-15T10:00:00Z")
  },
  {
    student_id: 2,
    course_code: "CS101",
    semester: "2022-ODD",
    rating: 2,
    comments: "Very fast paced, and the homework assignments were extremely difficult.",
    tags: ["challenging", "heavy-workload"],
    submitted_at: ISODate("2022-12-16T14:30:00Z")
  },
  {
    student_id: 5,
    course_code: "CS101",
    semester: "2022-ODD",
    rating: 4,
    comments: "Great content. Learnt a lot, but the exam questions were tricky.",
    tags: ["challenging", "informative"],
    submitted_at: ISODate("2022-12-17T09:15:00Z")
  },
  {
    student_id: 3,
    course_code: "CS102",
    semester: "2022-ODD",
    rating: 3,
    comments: "DBMS course content was standard. Lectures could be more interactive.",
    tags: ["standard", "theoretical"],
    submitted_at: ISODate("2022-12-18T11:00:00Z")
  },
  {
    student_id: 6,
    course_code: "CS102",
    semester: "2022-ODD",
    rating: 1,
    comments: "Course was very unorganized and materials were out-of-date.",
    tags: ["poor-quality", "disorganized"],
    submitted_at: ISODate("2022-12-19T16:45:00Z")
  }
]);

// ============================================================================
// 2. Querying Arrays
// Find feedback for 'CS101' where the tags array contains 'challenging'.
// ============================================================================
db.feedback.find({
  course_code: "CS101",
  tags: "challenging"
});

// ============================================================================
// 3. Document Updates
// Update all documents with rating < 3 to add a new field needs_review: true.
// ============================================================================
db.feedback.updateMany(
  { rating: { $lt: 3 } },
  { $set: { needs_review: true } }
);

// ============================================================================
// 4. Aggregation Pipeline
// Filter to semester '2022-ODD', group by course_code to calculate average rating,
// and sort by average rating in descending order.
// ============================================================================
db.feedback.aggregate([
  // Stage 1: Filter documents matching semester '2022-ODD'
  {
    $match: {
      semester: "2022-ODD"
    }
  },
  // Stage 2: Group by course_code and calculate the average rating
  {
    $group: {
      _id: "$course_code",
      average_rating: { $avg: "$rating" }
    }
  },
  // Stage 3: Sort the groups by average_rating in descending order (-1)
  {
    $sort: {
      average_rating: -1
    }
  }
]);
