export interface TestCase {
  id: number;
  dataset_id: number;
  external_id: string;
  question: string;
  reference_answer: string;
  context: string | null;
  created_at: string;
}