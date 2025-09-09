// frontend/src/pages/SubmitAlert.jsx
export default function SubmitAlert() {
  return (
    <div>
      <h1>Submit Alert</h1>
      <form>
        <label>
          Location:
          <input type="text" name="location" />
        </label>
        <br />
        <label>
          Description:
          <textarea name="description"></textarea>
        </label>
        <br />
        <button type="submit">Submit</button>
      </form>
    </div>
  );
}
