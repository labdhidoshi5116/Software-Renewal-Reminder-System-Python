fetch("software_data.json")
  .then(res => res.json())
  .then(data => {
    const tbody = document.querySelector("#dataTable tbody");

    data.forEach((item, index) => {
      let status = "🟢 Active";
      if (item.days_left <= 7) status = "🔴 Expiring Soon";
      else if (item.days_left <= 15) status = "🟡 Warning";

      const row = document.createElement("tr");
      row.innerHTML = `
        <td>${item.software_name}</td>
        <td>${item.customer_name}</td>
        <td>${item.expiration_date}</td>
        <td>${item.days_left}</td>
        <td>
          <input type="number" class="form-control form-control-sm"
                 id="price-${index}" value="${item.renewal_price}">
        </td>
        <td>
          <button class="btn btn-success btn-sm"
                  onclick="savePrice(${index})">Save</button>
        </td>
        <td>${status}</td>
      `;
      tbody.appendChild(row);
    });
  });

function savePrice(index) {
  const price = document.getElementById(`price-${index}`).value;

  fetch("http://127.0.0.1:5000/update-price", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ index, price })
  })
  .then(res => res.json())
  .then(data => alert(data.message));
}
