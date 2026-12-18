using System.ComponentModel.DataAnnotations;

namespace ProductOrderApi.Models;

public class Product
{
    [Key]
    public int Id { get; set; }

    [Required]
    [StringLength(255, MinimumLength = 5)]
    public string Name { get; set; } = string.Empty;

    [Required]
    [Range(typeof(decimal), "0", "79228162514264337593543950335")]
    public decimal Price { get; set; }

    public string? Description { get; set; }

    [Required]
    [Range(0, int.MaxValue)]
    public int Quantity { get; set; }
}
